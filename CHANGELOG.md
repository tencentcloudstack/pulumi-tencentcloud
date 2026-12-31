CHANGELOG
=========

## 0.3.3(December 31, 2026)

* update terraform provider from v1.83.51 to v1.83.53

FEATURES:

* **New Resource:** `tencentcloud:Alb/healthCheckTemplate:HealthCheckTemplate`
* **New Resource:** `tencentcloud:Alb/listener:Listener`
* **New Resource:** `tencentcloud:Alb/listenerAdditionalCertificateAttachment:ListenerAdditionalCertificateAttachment`
* **New Resource:** `tencentcloud:Alb/loadBalancerBandwidthPackageAttachment:LoadBalancerBandwidthPackageAttachment`
* **New Resource:** `tencentcloud:Alb/rule:Rule`
* **New Resource:** `tencentcloud:Alb/targetGroup:TargetGroup`
* **New Resource:** `tencentcloud:Alb/targetGroupTarget:TargetGroupTarget`
* **New Resource:** `tencentcloud:Cbs/diskSecurityConfiguration:DiskSecurityConfiguration`
* **New Resource:** `tencentcloud:Cetcd/etcdInstance:EtcdInstance`
* **New Resource:** `tencentcloud:Cetcd/etcdSnapshot:EtcdSnapshot`
* **New Resource:** `tencentcloud:Cetcd/etcdSnapshotPolicy:EtcdSnapshotPolicy`
* **New Resource:** `tencentcloud:Cngw/llmModelService:LlmModelService`
* **New Resource:** `tencentcloud:Organization/attachPolicy:AttachPolicy`
* **New Resource:** `tencentcloud:Organization/enablePolicyType:EnablePolicyType`
* **New Resource:** `tencentcloud:Organization/policy:Policy`
* **New Resource:** `tencentcloud:Tione/notebook:Notebook`
* **New Resource:** `tencentcloud:Tione/trainingTask:TrainingTask`
* **New Data Source:** `Alb/getSecurityPolicyCapabilities:getSecurityPolicyCapabilities`
* **New Data Source:** `Alb/getSystemSecurityPolicies:getSystemSecurityPolicies`
* **New Data Source:** `Alb/getZones:getZones`
* **New Data Source:** `Csip/getCustomRiskRules:getCustomRiskRules`
* **New Data Source:** `Csip/getOrganizationUserInfo:getOrganizationUserInfo`
* **New Data Source:** `Monitor/getExporterIntegrations:getExporterIntegrations`
* **New Data Source:** `Monitor/getPrometheusTargetsTmp:getPrometheusTargetsTmp`
* **New Data Source:** `Organization/getListPoliciesForTarget:getListPoliciesForTarget`
* **New Data Source:** `Organization/getListTargetsForPolicy:getListTargetsForPolicy`
* **New Data Source:** `Organization/getPolicies:getPolicies`
* **New Data Source:** `Tione/getBillingResourceGroupAttachedWorkspaces:getBillingResourceGroupAttachedWorkspaces`
* **New Data Source:** `Tione/getBillingResourceGroups:getBillingResourceGroups`

ENHANCEMENTS:

* resource/Alb/loadBalancer:LoadBalancer: update params
* resource/Cdwdoris/instance:Instance: add new params, update params
* resource/Cynosdb/cluster:Cluster: add new params
* resource/Cynosdb/readonlyInstance:ReadonlyInstance: add new params
* resource/Ssm/productSecret:ProductSecret: add new params
* resource/Ssm/secretVersion:SecretVersion: add new params
* resource/Ssm/secretVersionV2:SecretVersionV2: add new params

## 0.3.2(December 24, 2026)

* update terraform provider from v1.83.50 to v1.83.51

FEATURES:

* **New Resource:** `tencentcloud:Ckafka/systemMaintenanceTimeConfig:SystemMaintenanceTimeConfig`
* **New Resource:** `tencentcloud:Config/aggregateConfigRule:AggregateConfigRule`
* **New Resource:** `tencentcloud:Kubernetes/imageCache:ImageCache`
* **New Resource:** `tencentcloud:Teo/logStore:LogStore`
* **New Resource:** `tencentcloud:Tione/export:Export`
* **New Resource:** `tencentcloud:Tione/modelService:ModelService`
* **New Resource:** `tencentcloud:Waf/blockPage:BlockPage`
* **New Resource:** `tencentcloud:Waf/responsePage:ResponsePage`
* **New Resource:** `tencentcloud:Wedata/resourceGroup:ResourceGroup`
* **New Data Source:** `Cetcd/getInstances:getInstances`
* **New Data Source:** `Cetcd/getRpcMethodList:getRpcMethodList`
* **New Data Source:** `Cloudaudit/getAudit:getAudit`
* **New Data Source:** `Config/getAggregateConfigRuleEvaluationResults:getAggregateConfigRuleEvaluationResults`
* **New Data Source:** `Config/getAggregateConfigRuleResourceEvaluationResults:getAggregateConfigRuleResourceEvaluationResults`
* **New Data Source:** `Config/getAggregateConfigRules:getAggregateConfigRules`
* **New Data Source:** `Tione/getBillingResourceGroup:getBillingResourceGroup`
* **New Data Source:** `Tione/getEvents:getEvents`
* **New Data Source:** `Tione/getImages:getImages`
* **New Data Source:** `Tione/getLogs:getLogs`
* **New Data Source:** `Tione/getNotebooks:getNotebooks`
* **New Data Source:** `Tione/getTrainingTasks:getTrainingTasks`
* **New Data Source:** `Waf/getCustomPageRule:getCustomPageRule`

ENHANCEMENTS:

* resource/Cls/alarmNotice:AlarmNotice: update params
* resource/Redis/ssl:Ssl: add new params, update params

## 0.3.1(December 17, 2026)

* update terraform provider from v1.83.42 to v1.83.50

FEATURES:

* **New Resource:** `tencentcloud:Ags/sandboxInstance:SandboxInstance`
* **New Resource:** `tencentcloud:Alb/loadBalancer:LoadBalancer`
* **New Resource:** `tencentcloud:Antiddos/protection:Protection`
* **New Resource:** `tencentcloud:Antiddos/protectionPolicy:ProtectionPolicy`
* **New Resource:** `tencentcloud:Antiddos/protectionResource:ProtectionResource`
* **New Resource:** `tencentcloud:Cam/userWo:UserWo`
* **New Resource:** `tencentcloud:Cos/vectorBucket:VectorBucket`
* **New Resource:** `tencentcloud:Cos/vectorBucketPolicy:VectorBucketPolicy`
* **New Resource:** `tencentcloud:Cos/vectorIndex:VectorIndex`
* **New Resource:** `tencentcloud:Databuddy/analysisSpace:AnalysisSpace`
* **New Resource:** `tencentcloud:Fwm/edgeAclRuleOrderConfig:EdgeAclRuleOrderConfig`
* **New Resource:** `tencentcloud:Fwm/natAclRuleOrderConfig:NatAclRuleOrderConfig`
* **New Resource:** `tencentcloud:Fwm/securityGroupRuleOrderConfig:SecurityGroupRuleOrderConfig`
* **New Resource:** `tencentcloud:Fwm/strategyOrderConfig:StrategyOrderConfig`
* **New Resource:** `tencentcloud:Fwm/vpcAclRuleOrderConfig:VpcAclRuleOrderConfig`
* **New Resource:** `tencentcloud:Makers/project:Project`
* **New Resource:** `tencentcloud:Makers/projectEnvs:ProjectEnvs`
* **New Resource:** `tencentcloud:Makers/zoneCustomDomain:ZoneCustomDomain`
* **New Resource:** `tencentcloud:Monitor/dispenseExternalRule:DispenseExternalRule`
* **New Resource:** `tencentcloud:Oceanus/cluster:Cluster`
* **New Resource:** `tencentcloud:Tdmysql/cloneInstance:CloneInstance`
* **New Resource:** `tencentcloud:Tdmysql/dbsBackup:DbsBackup`
* **New Resource:** `tencentcloud:Tdmysql/dbsBackupPolicyConfig:DbsBackupPolicyConfig`
* **New Resource:** `tencentcloud:Tdmysql/standbyDbInstance:StandbyDbInstance`
* **New Resource:** `tencentcloud:Tdmysql/user:User`
* **New Resource:** `tencentcloud:Tdmysql/userPrivilegeConfig:UserPrivilegeConfig`
* **New Resource:** `tencentcloud:Tokenhub/apiKey:ApiKey`
* **New Data Source:** `Ags/getSandboxInstances:getSandboxInstances`
* **New Data Source:** `Cetcd/getAvailableVersions:getAvailableVersions`
* **New Data Source:** `Cetcd/getQuota:getQuota`
* **New Data Source:** `Cetcd/getRegions:getRegions`
* **New Data Source:** `Cos/getVectorBuckets:getVectorBuckets`
* **New Data Source:** `Cos/getVectorIndexes:getVectorIndexes`
* **New Data Source:** `Csip/getCheckViewRisks:getCheckViewRisks`
* **New Data Source:** `Makers/getDeploymentLog:getDeploymentLog`
* **New Data Source:** `Makers/getDeployments:getDeployments`
* **New Data Source:** `Monitor/getDispenseRegion:getDispenseRegion`
* **New Data Source:** `Monitor/getExtMetric:getExtMetric`
* **New Data Source:** `Monitor/getExtNamespace:getExtNamespace`
* **New Data Source:** `Tdmysql/getDbEngines:getDbEngines`
* **New Data Source:** `Tdmysql/getSaleInfo:getSaleInfo`
* **New Data Source:** `Tdmysql/getSpecs:getSpecs`
* **New Data Source:** `Teo/getAvailableOriginAclFamily:getAvailableOriginAclFamily`

ENHANCEMENTS:

* resource/Bh/resource:Resource: add new params
* resource/Cdn/domain:Domain: update params
* resource/Cfs/fileSystem:FileSystem: add new params
* resource/Cls/ckafkaConsumer:CkafkaConsumer: add new params, update params
* resource/Cls/cloudProductLogTaskV2:CloudProductLogTaskV2: add new params
* resource/Kubernetes/nativeNodePool:NativeNodePool: update params
* resource/Mongodb/instance:Instance: update params
* resource/Mongodb/readonlyInstance:ReadonlyInstance: update params
* resource/Mongodb/shardingInstance:ShardingInstance: update params
* resource/Mongodb/standbyInstance:StandbyInstance: update params
* resource/Monitor/grafanaInstance:GrafanaInstance: add new params
* resource/Mqtt/authorizationPolicy:AuthorizationPolicy: add new params
* resource/Mysql/instanceEncryptionOperation:InstanceEncryptionOperation: update params
* resource/Sqlserver/instanceTde:InstanceTde: add new params
* resource/Teo/securityPolicyConfig:SecurityPolicyConfig: update params
* resource/Waf/customRule:CustomRule: add new params
* datasource/Emr/getInstance:getInstance: add new params, update params

## 0.3.0(November 17, 2026)

* update terraform provider from v1.83.24 to v1.83.42

FEATURES:

* **New Resource:** `tencentcloud:Ags/sandboxTool:SandboxTool`
* **New Resource:** `tencentcloud:Bdrc/disasterRecoveryProtectGroup:DisasterRecoveryProtectGroup`
* **New Resource:** `tencentcloud:Bdrc/disasterRecoverySitePair:DisasterRecoverySitePair`
* **New Resource:** `tencentcloud:Bdrc/disasterRecoveryVpcMapping:DisasterRecoveryVpcMapping`
* **New Resource:** `tencentcloud:Bdrc/instanceCopyPair:InstanceCopyPair`
* **New Resource:** `tencentcloud:Bdrc/securityGroupMapping:SecurityGroupMapping`
* **New Resource:** `tencentcloud:Cam/updatePasswordRuleConfig:UpdatePasswordRuleConfig`
* **New Resource:** `tencentcloud:Captcha/infoInternational:InfoInternational`
* **New Resource:** `tencentcloud:Captcha/ipWhiteListInternational:IpWhiteListInternational`
* **New Resource:** `tencentcloud:Cls/deliverTask:DeliverTask`
* **New Resource:** `tencentcloud:Cls/remoteWriteTask:RemoteWriteTask`
* **New Resource:** `tencentcloud:Cls/splunkDeliver:SplunkDeliver`
* **New Resource:** `tencentcloud:Config/aggregateCompliancePack:AggregateCompliancePack`
* **New Resource:** `tencentcloud:Config/aggregator:Aggregator`
* **New Resource:** `tencentcloud:Config/updateAggregateConfigDeliver:UpdateAggregateConfigDeliver`
* **New Resource:** `tencentcloud:Config/updateConfigDeliver:UpdateConfigDeliver`
* **New Resource:** `tencentcloud:Dbdc/dbCustomDisasterRecoverGroup:DbCustomDisasterRecoverGroup`
* **New Resource:** `tencentcloud:Dlc/metaDatabase:MetaDatabase`
* **New Resource:** `tencentcloud:Dts/syncJobConfig:SyncJobConfig`
* **New Resource:** `tencentcloud:Fwm/accountGroup:AccountGroup`
* **New Resource:** `tencentcloud:Fwm/cfwManagedConfig:CfwManagedConfig`
* **New Resource:** `tencentcloud:Fwm/cfwShareRoleConfig:CfwShareRoleConfig`
* **New Resource:** `tencentcloud:Fwm/edgeAclRule:EdgeAclRule`
* **New Resource:** `tencentcloud:Fwm/memberGroupConfig:MemberGroupConfig`
* **New Resource:** `tencentcloud:Fwm/natAclRule:NatAclRule`
* **New Resource:** `tencentcloud:Fwm/ruleGroup:RuleGroup`
* **New Resource:** `tencentcloud:Fwm/securityGroupRule:SecurityGroupRule`
* **New Resource:** `tencentcloud:Fwm/strategy:Strategy`
* **New Resource:** `tencentcloud:Fwm/vpcAclRule:VpcAclRule`
* **New Resource:** `tencentcloud:Ioa/companyDirectoryConfig:CompanyDirectoryConfig`
* **New Resource:** `tencentcloud:Ioa/deliveryServer:DeliveryServer`
* **New Resource:** `tencentcloud:Ioa/deliveryStrategy:DeliveryStrategy`
* **New Resource:** `tencentcloud:Mongodb/scaleUpDbInstanceCpu:ScaleUpDbInstanceCpu`
* **New Resource:** `tencentcloud:Mysql/cloneInstance:CloneInstance`
* **New Resource:** `tencentcloud:Postgres/auditLogFile:AuditLogFile`
* **New Resource:** `tencentcloud:Redis/backupEncrypt:BackupEncrypt`
* **New Resource:** `tencentcloud:Redis/instancePasswordPolicyConfig:InstancePasswordPolicyConfig`
* **New Resource:** `tencentcloud:Tag/attachmentV2:AttachmentV2`
* **New Resource:** `tencentcloud:Tdmysql/dbInstance:DbInstance`
* **New Resource:** `tencentcloud:Teo/dnsRecordsStatus:DnsRecordsStatus`
* **New Data Source:** `Antiddos/getDdosBlockRecords:getDdosBlockRecords`
* **New Data Source:** `Billing/getBillDetail:getBillDetail`
* **New Data Source:** `Cam/getAccounts:getAccounts`
* **New Data Source:** `Cat/getInstantTasks:getInstantTasks`
* **New Data Source:** `Cat/getNodeGroups:getNodeGroups`
* **New Data Source:** `Cat/getProbeMetricTagValues:getProbeMetricTagValues`
* **New Data Source:** `Cat/getProbeTasks:getProbeTasks`
* **New Data Source:** `Cdwdoris/getInstanceNodes:getInstanceNodes`
* **New Data Source:** `Ckafka/getRoutes:getRoutes`
* **New Data Source:** `Config/getListAggregateCompliancePacks:getListAggregateCompliancePacks`
* **New Data Source:** `Config/getListAggregators:getListAggregators`
* **New Data Source:** `Dlc/getTcLakeMetaInstance:getTcLakeMetaInstance`
* **New Data Source:** `Kubernetes/getAddonValues:getAddonValues`
* **New Data Source:** `Monitor/getGrafanaVersions:getGrafanaVersions`
* **New Data Source:** `Teo/getBillingData:getBillingData`
* **New Data Source:** `Teo/getIpGroupReferences:getIpGroupReferences`

ENHANCEMENTS:

* resource/Bh/resource:Resource: update params
* resource/Cbs/snapshotPolicy:SnapshotPolicy: add new params, update params
* resource/Cbs/storage:Storage: add new params
* resource/Ccn/instancesAcceptAttach:InstancesAcceptAttach: update params
* resource/Cdn/domain:Domain: update params
* resource/Cdwdoris/instance:Instance: add new params
* resource/Cfs/fileSystem:FileSystem: add new params
* resource/Ckafka/route:Route: add new params
* resource/Clb/logTopic:LogTopic: add new params
* resource/Cls/alarmNotice:AlarmNotice: add new params
* resource/Cls/dataTransform:DataTransform: update params
* resource/Cls/logset:Logset: add new params, update params
* resource/Cls/scheduledSql:ScheduledSql: add new params, update params
* resource/Cos/bucket:Bucket: update params
* resource/Cynosdb/clusterSlaveZone:ClusterSlaveZone: add new params
* resource/Dbdc/dbCustomCluster:DbCustomCluster: add new params
* resource/Dbdc/dbCustomNode:DbCustomNode: add new params
* resource/Dcx/instance:Instance: update params
* resource/Dlc/user:User: add new params, update params
* resource/Dts/syncJob:SyncJob: update params
* resource/Elasticsearch/instance:Instance: add new params
* resource/Emr/clusterV2:ClusterV2: add new params
* resource/Instance/instance:Instance: add new params
* resource/Kms/key:Key: add new params
* resource/Kubernetes/clusterAttachment:ClusterAttachment: add new params
* resource/Kubernetes/nativeNodePool:NativeNodePool: update params
* resource/Kubernetes/nodePool:NodePool: update params
* resource/Mongodb/instance:Instance: add new params
* resource/Mongodb/readonlyInstance:ReadonlyInstance: add new params
* resource/Mongodb/shardingInstance:ShardingInstance: add new params
* resource/Mongodb/standbyInstance:StandbyInstance: add new params
* resource/Monitor/alarmPolicy:AlarmPolicy: add new params
* resource/Mysql/instance:Instance: add new params
* resource/Mysql/readonlyInstance:ReadonlyInstance: add new params
* resource/PrivateDns/zone:Zone: update params
* resource/Reserve/ipAddress:IpAddress: update params
* resource/Ses/domain:Domain: add new params
* resource/Sqlserver/basicInstance:BasicInstance: add new params
* resource/Sqlserver/generalCloudInstance:GeneralCloudInstance: add new params
* resource/Ssm/secret:Secret: add new params
* resource/Tcr/replication:Replication: update params
* resource/Tdmq/professionalCluster:ProfessionalCluster: add new params
* resource/Teo/bindSecurityTemplate:BindSecurityTemplate: add new params
* resource/Teo/configGroupVersion:ConfigGroupVersion: add new params
* resource/Teo/loadBalancer:LoadBalancer: update params
* resource/Teo/securityPolicyConfig:SecurityPolicyConfig: update params
* resource/Teo/webSecurityTemplate:WebSecurityTemplate: add new params, update params
* resource/Vdb/instance:Instance: add new params, update params
* resource/Vod/aigcApiToken:AigcApiToken: add new params
* resource/Vod/aigcQuota:AigcQuota: add new params
* resource/Wedata/project:Project: update params
* resource/Wedata/triggerWorkflow:TriggerWorkflow: update params
* datasource/Dts/getSyncJobs:getSyncJobs: update params
* datasource/Teo/getConfigGroupVersionDetail:getConfigGroupVersionDetail: update params
* datasource/Teo/getEnvironments:getEnvironments: update params

## v0.1.2

- Set `X-TC-RequestClient` req header by overwriting connectivity ReqClient
- Add provider Logo
- Add GitHub action for pull-request checking.

## v0.1.1

- fix unchanged python doc after run `build_python`

## v0.1.0

- add docs for website, optimize existing documents
- remove unused terraform.log file in example
- add example vpc code

## v0.0.5

- Support NuGet publish
- Provide minimal examples

## v0.0.4

- Define `PluginDownloadUrl`

## v0.0.3

- Set go version to 1.19.x for release matrix

## v0.0.2

- Set go version to 1.19.x for publish matrix

## v0.0.1

- Define release.yml of GitHub Action.

## v0.0.0

- Initialize commit
