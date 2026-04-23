# YACE

## Description

Deploy [YACE - yet another cloudwatch exporter](https://github.com/prometheus-community/yet-another-cloudwatch-exporter) using ansible.

### Requirements

Role expects to be provided with the following information:
* `yace_exporter_configuration` - the actual YACE configuration
* `yace_exporter_iam_configuration` - a JSON formatted IAM policy

### Example
Minimum YACE config that will fetch EC2 CPU usage, with a minimum IAM policy required for that.

```yaml
yace_exporter_configuration:
  apiVersion: v1alpha1
  discovery:
    jobs:
      - type: AWS/EC2
        regions:
          - eu-west-1
        metrics:
          - name: CPUUtilization
            statistics:
              - Average
            period: 300
            length: 300
```

```yaml
  yace_exporter_iam_configuration: |
  {
      "Version": "2012-10-17",
      "Statement": [
          {
              "Action": [
                  "tag:GetResources",
                  "cloudwatch:GetMetricData",
                  "cloudwatch:GetMetricStatistics",
                  "cloudwatch:ListMetrics",
                  "ec2:DescribeSpotFleetRequests"
              ],
              "Effect": "Allow",
              "Resource": "*"
          }
      ]
  }
  ```

For more details on setting up the YACE exporter config, refer to:
https://github.com/prometheus-community/yet-another-cloudwatch-exporter

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
# Default variables for YACE Exporter role
yace_exporter:
  version: "0.65.0"  # Adjust as needed
# Construct the download URL using the version variable.
  download_url: "https://github.com/prometheus-community/yet-another-cloudwatch-exporter/releases/download/v{{ yace_exporter.version }}/yet-another-cloudwatch-exporter-{{ yace_exporter.version }}.linux-amd64.tar.gz"

# Directories and file locations
  install_dir: "/usr/local/bin"
  system_user: "yace-exporter"
  system_group: "yace-exporter"
# Service runtime options
  listen_address: "0.0.0.0:9105"
  service_name: "yace_exporter"
  scraping_interval: 60

# YACE configuration
  configuration:
    apiVersion: v1alpha1
    sts-region: eu-west-2
    discovery:
      jobs:
        - type: AWS/RDS
          roles:
            - roleArn: "arn:aws:iam::{{ ansible_ec2_instance_identity_document_accountid }}:role/YaceExporterRole"
          regions:
            - eu-west-1
          searchTags:
            - key: Ansible
              value: managed
          metrics:
            - name: CPUUtilization
              statistics:
                - Average
              period: 300
              length: 300
            - name: DatabaseConnections
              statistics:
                - Average
                - Sum
              period: 300
              length: 300
          dimensionNameRequirements:
            - DBInstanceIdentifier

 # Server IAM policy to allow YACE service to pull metrics
  iam_configuration: |
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Action": [
           "tag:GetResources",
           "cloudwatch:GetMetricData",
           "cloudwatch:GetMetricStatistics",
           "cloudwatch:ListMetrics",
           "autoscaling:DescribeAutoScalingGroups",
           "iam:ListAccountAliases"
         ],
         "Effect": "Allow",
         "Resource": "*"
       }
     ]
   }
```

<!--ENDROLEVARS-->
