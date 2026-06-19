# AWS ACL
Creates an ACL to be attached to a CloudFront distribution or an Application Load Balancer (ALB).

## Default variables to create WAF
If the var is list type, it will go through the process of creating and assignng rules to WAF
aws_acl.yml needs to be located in global or regional vars

If you don't need one of the rules on the WAF, we can just remove it from the "rules"

Since IP set is a thing under WAF, we have option to create, update and use existing set:

IP set with a list of IPs will be marked as a thing that needs to be created/updated

If its defined only with rule_name, set_name, action and priority (leaving the list empty) it will just search existing set and assign it to WAF

## Default variables to Assign WAF to CF/ALB
If the var is dict type, it will go through the process assignng WAF to CF/ALB
aws_acl.yml needs to be located in resource vars

Make sure to use "us-east-1" for CLOUDFRONT scope
or define region where the ALB is located with REGIONAL scope
```yaml
---
aws_acl:
  name: "{{ _infra_name }}_main_acl"
  scope: CLOUDFRONT # Can be REGIONAL for ALBs
  region: "us-east-1"
```
<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
aws_acl:
  - name: "{{ _infra_name }}_main_acl"
    json: waf.json # name of the file located in the files folder located in the root of the repo
    description: "Master ACL for CF done through files/waf.json"
    scope: CLOUDFRONT # Can be REGIONAL for ALBs
    region: "us-east-1"
    tags: "{{ _aws_tags }}"
    recreate: false # set to true to creating the ACL
    default_action: "Allow" # Default action if no rules are triggered, can be Block

```

<!--ENDROLEVARS-->
