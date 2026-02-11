# AWS OpenSearch
Creates an OpenSearch or Elasticsearch domain using the [AWS OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html).

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
aws_opensearch:
  aws_profile: "{{ _aws_profile }}"
  aws_region: "{{ _aws_region }}"
  domain_name: example
  tags: {}
  engine_version: OpenSearch_2.5 # e.g. OpenSearch_1.0 or Elasticsearch_6.8
  instance_type: t3.medium.search
  instance_count: 1
  zone_awareness: false
  dedicated_master: false
  availability_zone_count: 1
  warm_enabled: false
  cold_storage: false
  volume_type: "gp2"
  volume_size: 10
  subnets:
    - "subnet-aaaaaaaa"
    - "subnet-bbbbbbbb"
  security_groups: [] # list of security group names, converted to IDs by aws_security_groups role
  automated_snapshot_start_hour: 3
  auto_tune: "DISABLED" # not supported when t3's are used
  # List of maintenance schedules to use if auto_tune is set to "ENABLED":
  #auto_tune_maintenance_schedules:
  #  - start_at: "2022-08-10"
  #    duration:
  #      value: 2
  #      unit: "HOURS"
  #    cron_expression_for_recurrence: "cron(0 2 * * *)"
  wait: true
  wait_timeout: 1800 # Default is 300 seconds, but in fact the domain becomes available in about 30 minutes.
  # advanced_security requires all the options below enabled. Uncomment and set them together.
  # See https://docs.ansible.com/projects/ansible/latest/collections/community/aws/opensearch_module.html
  # advanced_security_options:
  #   enabled: true
  #   internal_user_database_enabled: true
  #   master_user_options:
  #     master_user_name: admin
  #     master_user_password: secret
  # node_to_node_encryption_options:
  #   enabled: true
  # encryption_at_rest_options:
  #   enabled: true
  # domain_endpoint_options:
  #   enforce_https: true

```

<!--ENDROLEVARS-->
