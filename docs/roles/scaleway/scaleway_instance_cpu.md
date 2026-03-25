# Scaleway instance: CPU
Creates a CPU server instance.

Instance details are saved in the `_scaleway_instance_cpu_instance` variable.

## Networking instances at Scaleway
Servers that are to stand alone and serve public applications can never be in a Private Network. Private networks do not support public addressing, instead you must create a NAT gateway and enable the 'SSH Bastion' feature to allow SSH access to machines in the private network. In general you would only use private networks for auto-scaling groups.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_instance_cpu:
  client_bin: "{{ _init_scaleway_client_bin }}"
  name: example
  domain_name: dev1.example.com
  hostname: "{{ _scaleway_resource_name }}"
  zone: "{{ _init_scaleway_region }}-1"
  project_name: "{{ _init_scaleway_project }}"
  vpc_name: "{{ _init_scaleway_vpc }}"
  key_name: "{{ _ce_provision_username }}@{{ ansible_hostname }}" # This needs to match your "provision" user SSH key.
  # pubkey must match a public key in the user_provision role's variables
  pubkey: ""  # The contents of the controller's public key to place in authorized_keys on boot, usually handled by a lookup()
  state: present
  volume_size: 30  # size in GB
  cleanup: true  # set to false to leave artifacts behind after server build
  create_ip: true  # set to false if you want to specify an existing IP or Scaleway to generate an IP - set `public_ip_id: dynamic` in the latter case
  create_sg: true  # set to false if you do not want to create an SG for this instance (perhaps you have one already)
  network: ""  # the name of the private network to place the instance in, empty string to skip and use public network
  # See https://www.scaleway.com/en/pricing/virtual-instances/
  type: DEV1-S
  # See https://www.scaleway.com/en/developers/api/instances/#path-images-list-instance-images
  image_query:
    arch: x86_64
    name: Debian Bookworm
  #image: 213115bb-b69f-4309-9995-91bc53903ba4  # usually automatic, overrides looking up an image with image_query
  #public_ip_id: dd9e8df6-6775-4863-b517-e0b0ee3d7477  # usually automatic, use to specify an existing IP or set to 'dynamic' to auto-assign
  #security_group_id: d76b96e1-bc9b-4f2d-9c65-923a2ebbad3a  # usually automatic, use to specify an existing SG
  #query_parameters: {}  # a dict of additional parameters, undocumented
  enable_ipv6: false
  scaleway_tags:
    - "{{ _scaleway_resource_name }}"
    - "{{ _env_type }}"
    - "{{ _profile }}"
  # See scaleway_security_group role for documentation
  security_group:
    inbound_default_policy: drop
    outbound_default_policy: drop
    stateful: true
    organization_default: false
    rules:
      - cidr_ip: 0.0.0.0/0
        from_port: 8
        proto: ICMP
        action: accept
        state: present
        rule_desc: Allow ICMP IPv4 ping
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
