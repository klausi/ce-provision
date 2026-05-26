# AWS Backup Validation

Creates AWS Restore testing plan for EC2 and RDS, EventBridge rule that gets triggered by restore testing and Lambda backup validation that will check and notify about the restored instance.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
aws_backup_validation:
  repo_domain: "gitlab.codeenigma.net"
  repo_group: "functions"
  function_list:
    - ec2_test_instance
    - rds_test_instance
    - aurora_create_instance
    - aurora_test_instance
    - validation_report
    - assign_rt_instances

```

<!--ENDROLEVARS-->
