#!/usr/bin/env python3
"""Generate CHANGELOG.md entries by diffing the Pulumi schema between git tags."""

from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any

SCHEMA_PATH = "provider/cmd/pulumi-resource-tencentcloud/schema.json"
GOMOD_PATH = "provider/go.mod"
CHANGELOG_PATH = "CHANGELOG.md"
MIN_VERSION = (0, 3, 0)
STABLE_TAG_RE = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
HEADING_RE = re.compile(r"^##\s+v?(\d+)\.(\d+)\.(\d+)(?:\([^)]*\))?\s*$")
MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True)


def release_tags() -> list[str]:
    tags = []
    for tag in git("tag", "--list", "v*").splitlines():
        match = STABLE_TAG_RE.match(tag)
        if match:
            tags.append((tuple(int(part) for part in match.groups()), tag))
    return [tag for _, tag in sorted(tags)]


def tag_version(tag: str) -> tuple[int, int, int]:
    match = STABLE_TAG_RE.match(tag)
    if not match:
        raise ValueError(f"invalid release tag: {tag}")
    return tuple(int(part) for part in match.groups())


def tag_date(tag: str) -> str:
    date_text = git("show", "-s", "--format=%cs", tag).strip()
    year, month, day = (int(part) for part in date_text.split("-"))
    return f"{MONTHS[month - 1]} {day:02d}, {year}"


def load_json_at(tag: str, path: str) -> dict[str, Any] | None:
    try:
        raw = subprocess.check_output(
            ["git", "show", f"{tag}:{path}"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
        return json.loads(raw)
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        return None


def provider_version(tag: str) -> str | None:
    try:
        gomod = subprocess.check_output(
            ["git", "show", f"{tag}:{GOMOD_PATH}"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        return None
    match = re.search(
        r"github\.com/tencentcloudstack/terraform-provider-tencentcloud\s+(\S+)",
        gomod,
    )
    return match.group(1) if match else None


def strip_package(token: str) -> str:
    return token.split(":", 1)[1] if ":" in token else token


def normalize(value: Any) -> Any:
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key == "description":
                continue
            if item is None or item == [] or item == {}:
                continue
            result[key] = normalize(item)
        return result
    if isinstance(value, list):
        return [normalize(item) for item in value]
    return value


def collect_refs(value: Any, refs: set[str]) -> None:
    if isinstance(value, dict):
        ref = value.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/types/"):
            refs.add(ref[len("#/types/") :])
        for item in value.values():
            collect_refs(item, refs)
    elif isinstance(value, list):
        for item in value:
            collect_refs(item, refs)


def changed_type_tokens(
    old_schema: dict[str, Any], new_schema: dict[str, Any]
) -> set[str]:
    old_types = old_schema.get("types") or {}
    new_types = new_schema.get("types") or {}
    changed = set()
    reverse_refs: dict[str, set[str]] = defaultdict(set)
    for token in old_types.keys() & new_types.keys():
        if normalize(old_types[token]) != normalize(new_types[token]):
            changed.add(token)
        refs: set[str] = set()
        collect_refs(new_types[token], refs)
        for ref in refs:
            reverse_refs[ref].add(token)
    queue = list(changed)
    while queue:
        token = queue.pop()
        for parent in reverse_refs.get(token, ()):
            if parent not in changed:
                changed.add(parent)
                queue.append(parent)
    return changed


def property_changed(
    old_property: Any, new_property: Any, changed_types: set[str]
) -> bool:
    if normalize(old_property) != normalize(new_property):
        return True
    refs: set[str] = set()
    collect_refs(new_property, refs)
    return bool(refs & changed_types)


def diff_property_maps(
    old_props: dict[str, Any] | None,
    new_props: dict[str, Any] | None,
    old_required: list[str] | None,
    new_required: list[str] | None,
    changed_types: set[str],
) -> tuple[set[str], set[str], set[str]]:
    old_props = old_props or {}
    new_props = new_props or {}
    added = set(new_props) - set(old_props)
    removed = set(old_props) - set(new_props)
    updated = {
        field
        for field in set(old_props) & set(new_props)
        if property_changed(old_props[field], new_props[field], changed_types)
    }

    old_req = set(old_required or [])
    new_req = set(new_required or [])
    for field in old_req ^ new_req:
        if field in old_props and field in new_props:
            updated.add(field)

    updated -= added
    updated -= removed
    return added, removed, updated


def diff_entity(
    old_data: dict[str, Any],
    new_data: dict[str, Any],
    changed_types: set[str],
    *,
    is_datasource: bool,
) -> tuple[set[str], set[str], set[str]]:
    added: set[str] = set()
    removed: set[str] = set()
    updated: set[str] = set()

    if is_datasource:
        for section in ("inputs", "outputs"):
            old_section = old_data.get(section) or {}
            new_section = new_data.get(section) or {}
            add, rm, upd = diff_property_maps(
                old_section.get("properties"),
                new_section.get("properties"),
                old_section.get("required"),
                new_section.get("required"),
                changed_types,
            )
            added |= add
            removed |= rm
            updated |= upd
    else:
        for props_key, required_key in (
            ("inputProperties", "requiredInputs"),
            ("properties", "required"),
        ):
            add, rm, upd = diff_property_maps(
                old_data.get(props_key),
                new_data.get(props_key),
                old_data.get(required_key),
                new_data.get(required_key),
                changed_types,
            )
            added |= add
            removed |= rm
            updated |= upd

    updated -= added
    updated -= removed
    return added, removed, updated


def format_action(added: set[str], removed: set[str], updated: set[str]) -> str:
    actions = []
    if added:
        actions.append("add new params")
    if updated:
        actions.append("update params")
    if removed:
        actions.append("remove params")
    return ", ".join(actions)


def build_entry(tag: str, previous_tag: str | None) -> str | None:
    old_schema = load_json_at(previous_tag, SCHEMA_PATH) if previous_tag else None
    new_schema = load_json_at(tag, SCHEMA_PATH)
    if new_schema is None:
        raise RuntimeError(f"{tag}: missing {SCHEMA_PATH}")
    if previous_tag is not None and old_schema is None:
        raise RuntimeError(f"{previous_tag}: missing {SCHEMA_PATH}")

    old_version = provider_version(previous_tag) if previous_tag else None
    new_version = provider_version(tag)

    old_resources = (old_schema or {}).get("resources", {})
    new_resources = new_schema.get("resources", {})
    old_functions = {
        token: value
        for token, value in (old_schema or {}).get("functions", {}).items()
        if not token.startswith("pulumi:")
    }
    new_functions = {
        token: value
        for token, value in new_schema.get("functions", {}).items()
        if not token.startswith("pulumi:")
    }

    changed_types: set[str] = set()
    if old_schema is not None:
        changed_types = changed_type_tokens(old_schema, new_schema)

    new_resource_entries = sorted(new_resources.keys() - old_resources.keys())
    new_datasource_entries = sorted(new_functions.keys() - old_functions.keys())

    enhancements = []
    for token in old_resources.keys() & new_resources.keys():
        added, removed, updated = diff_entity(
            old_resources[token],
            new_resources[token],
            changed_types,
            is_datasource=False,
        )
        if not (added or removed or updated):
            continue
        enhancements.append((0, token, format_action(added, removed, updated)))

    for token in old_functions.keys() & new_functions.keys():
        added, removed, updated = diff_entity(
            old_functions[token],
            new_functions[token],
            changed_types,
            is_datasource=True,
        )
        if not (added or removed or updated):
            continue
        enhancements.append((1, token, format_action(added, removed, updated)))

    if not new_resource_entries and not new_datasource_entries and not enhancements:
        if previous_tag is not None and old_version == new_version:
            return None

    version = tag.lstrip("v")
    lines = [f"## {version}({tag_date(tag)})", ""]
    if old_version and new_version:
        lines.append(f"* update terraform provider from {old_version} to {new_version}")
    elif new_version:
        lines.append(f"* update terraform provider to {new_version}")
    else:
        lines.append("* update terraform provider")

    if new_resource_entries or new_datasource_entries:
        lines.extend(["", "FEATURES:", ""])
        for token in new_resource_entries:
            lines.append(f"* **New Resource:** `{token}`")
        for token in new_datasource_entries:
            lines.append(f"* **New Data Source:** `{strip_package(token)}`")

    if enhancements:
        lines.extend(["", "ENHANCEMENTS:", ""])
        for kind, token, action in sorted(enhancements):
            prefix = "resource" if kind == 0 else "datasource"
            lines.append(f"* {prefix}/{strip_package(token)}: {action}")

    return "\n".join(lines)


def parse_sections(content: str) -> tuple[list[str], list[tuple[tuple[int, int, int], str]]]:
    sections = []
    current_version = None
    current_lines = []
    preamble: list[str] = []

    for line in content.splitlines():
        match = HEADING_RE.match(line.strip())
        if match:
            if current_version is None:
                preamble = current_lines
            else:
                sections.append((current_version, "\n".join(current_lines).strip("\n")))
            current_version = tuple(int(part) for part in match.groups())
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_version is None:
        preamble = current_lines
    else:
        sections.append((current_version, "\n".join(current_lines).strip("\n")))

    return preamble, sections


def rebuild_changelog(
    content: str, generated: dict[tuple[int, int, int], str]
) -> str:
    preamble, sections = parse_sections(content)
    merged = {version: section for version, section in sections}
    merged.update(generated)

    header_lines = preamble or ["CHANGELOG", "========="]
    while header_lines and header_lines[-1].strip() == "":
        header_lines.pop()

    ordered = sorted(merged.items(), key=lambda item: item[0], reverse=True)
    body = "\n\n".join(section for _, section in ordered)
    if not body:
        return "\n".join(header_lines) + "\n"
    return "\n".join(header_lines) + "\n\n" + body + "\n"


def select_tags(tags: list[str], requested: str | None) -> list[str]:
    eligible = [tag for tag in tags if tag_version(tag) >= MIN_VERSION]
    if requested is None or requested == "all":
        return eligible
    if requested == "latest":
        return [eligible[-1]] if eligible else []

    if requested not in tags:
        raise ValueError(f"tag {requested} is not a released stable version tag")
    if tag_version(requested) < MIN_VERSION:
        raise ValueError(f"tag {requested} is older than v0.3.0")
    return [requested]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate CHANGELOG.md entries from released git tags."
    )
    parser.add_argument(
        "--tag",
        default=None,
        help="release tags to generate: default is all tags >= v0.3.0; "
        "supports 'latest', 'all', or a tag like v0.3.1",
    )
    parser.add_argument(
        "--output",
        default=CHANGELOG_PATH,
        help=f"path to the changelog file (default: {CHANGELOG_PATH})",
    )
    args = parser.parse_args()

    tags = release_tags()
    if not tags:
        print("no release tags found", file=sys.stderr)
        return 1

    try:
        selected_tags = select_tags(tags, args.tag)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if not selected_tags:
        print("no release tags to generate", file=sys.stderr)
        return 1

    generated: dict[tuple[int, int, int], str] = {}
    for tag in selected_tags:
        index = tags.index(tag)
        previous_tag = tags[index - 1] if index > 0 else None
        entry = build_entry(tag, previous_tag)
        if entry is not None:
            generated[tag_version(tag)] = entry

    output = Path(args.output)
    existing = (
        output.read_text(encoding="utf-8")
        if output.exists()
        else "CHANGELOG\n=========\n"
    )
    output.write_text(rebuild_changelog(existing, generated), encoding="utf-8")
    print(f"updated {output} for {', '.join(selected_tags)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
