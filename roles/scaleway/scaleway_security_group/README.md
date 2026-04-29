# Scaleway security group
With Scaleway you cannot layer security groups, you have one security group per server and they only apply to servers, no other type of infrastructure. This is why security groups are logically grouped with and created alongside instances, and not part of network setup.

Stores the security group details in the `_scaleway_security_group` variable, so they are accessible under `_scaleway_security_group.scaleway_security_group`.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_security_group:
  client_bin: "{{ _init_scaleway_client_bin }}"
  project_name: "{{ _init_scaleway_project }}"  # project-id will be determined automatically
  name: example
  description: Created by ce-provision and Ansible.
  state: present
  zone: "{{ _init_scaleway_region }}-1"
  inbound_default_policy: drop  # values are accept or drop
  outbound_default_policy: drop
  stateful: true  # this is Scaleway default, recommended - see https://www.scaleway.com/en/docs/instances/how-to/use-security-groups/#enabling-stateful-groups
  organization_default: false
  # See https://www.scaleway.com/en/developers/api/instances/#path-security-groups-set-security-group-rule
  rules:
    - cidr_ip: 0.0.0.0/0
      from_port: 8
      proto: ICMP
      action: accept  # values are accept or drop
      state: present
      rule_desc: Allow ICMP IPv4 ping  # API doesn't support setting a description, so this is effectively just a comment
    - cidr_ip: 0.0.0.0/0
      from_port: 22
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow inbound SSH
  rules_egress:
    - cidr_ip: 0.0.0.0/0
      from_port: 25
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to SMTP
    - cidr_ip: 0.0.0.0/0
      from_port: 53
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to DNS services
    - cidr_ip: 0.0.0.0/0
      from_port: 53
      proto: UDP
      action: accept
      state: present
      rule_desc: Allow outbound to DNS services
    - cidr_ip: 0.0.0.0/0
      from_port: 80
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to HTTP for package managers
    - cidr_ip: 0.0.0.0/0
      from_port: 443
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to HTTPS for package managers
    - cidr_ip: 0.0.0.0/0
      from_port: 465
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to encrypted SMTP
    - cidr_ip: 0.0.0.0/0
      from_port: 2049
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to NFS
    - cidr_ip: 0.0.0.0/0
      from_port: 3306
      proto: TCP
      action: accept
      state: present
      rule_desc: Allow outbound to MySQL

```

<!--ENDROLEVARS-->
