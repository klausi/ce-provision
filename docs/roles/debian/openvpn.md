# OpenVPN
This role installs [the `openvpn-install.sh`` bash script from GitHub](https://github.com/angristan/openvpn-install) and optionally runs it in headless mode.

## Server address
This will be detected automatically as the IP address of the server. If the server is configured with only internal addressing then the script will attempt to look up the public IP. To specify a value use `openvpn.nat_endpoint`.

## PAM authentication
There are two options here, one is simple PAM authentication against Linux users, the other is PAM authentication with LDAP. If you want to provide a custom PAM configuration you should set `openvpn.pam.enabled` to `true` and create your own template to override the `openvpn.pam.j2` template provided. This file is placed in `/etc/pam.d/openvpn` and loaded by the OpenVPN authentication module to perform authorisation checks.

The LDAP integration ships with a default configuration for PAM which, as above, can be overridden. It assumes the use of [our `pam_ldap` role](https://gitlab.com/code-enigma/ce-provision/-/tree/2.x/roles/debian/pam_ldap) for the LDAP variables and defaults to those values, but they can be set explicitly if required.

## Hardcoded values
At the moment we do not support headless customisation of encryption settings. This seems possible [by setting the right variables](https://github.com/angristan/openvpn-install/blob/master/openvpn-install.sh#L392-L401) and we'll add it later if we can. The defaults are sane, but please note the default cipher is `AES-128-GCM`. We have allowed for finding and replacing this value as part of our role.

[The client config directory is set to `/etc/openvpn/ccd`.](https://github.com/angristan/openvpn-install/blob/master/openvpn-install.sh#L900C19-L900C35)

<!--ROLEVARS-->
## Default variables
```yaml
---
openvpn:
  script_install_path: "/home/{{ user_provision.username }}"
  # "install --multi-client --subnet-ipv4 10.8.0.0 --dns custom --dns-primary 10.8.0.1 --cipher AES-256-GCM"
  # see https://github.com/angristan/openvpn-install/tree/master#install-options
  install_options: "install --cipher AES-256-GCM --cc-cipher TLS-ECDHE-ECDSA-WITH-AES-256-GCM-SHA384"
  cipher: AES-256-GCM
  tls_cipher: TLS-ECDHE-ECDSA-WITH-AES-256-GCM-SHA384
  fqdn: "" # fully qualified domain name of VPN server for use in client config, uses IP address if empty.
  allow_floating_client_ip: true # allow for ISP address change with DHCP (option float)
  # Provide a path to a directory, such as /etc/openvpn/client, to configure a directory where OpenVPN can look up default client configs.
  # See --client-config-dir in the manual - https://openvpn.net/community-resources/reference-manual-for-openvpn-2-0/
  # You can use a 'DEFAULT' file in the specified directory as an include or provide client-specific config, such as managed push routes.
  client_config_dir: "" # specify to set own config directory. If not set the default is /etc/openvpn/server/ccd.
  client_config_push_routes: false # if you are providing push routes in your client config, set this to true to remove the default ones.
  client_connect_dir: "" # specify the directory for client connect scripts
  push_routes_ipv4: [] # list of VPN push routes for ipv4 networks
    # Examples:
    # - "192.168.1.0 255.255.255.0" # push range 192.168.1.0/24, format = "IP-address/range netmask"
    # - "1.2.3.4 255.255.255.255" # push specific IP 1.2.3.4
  push_routes_ipv6: [] # list of VPN push routes for ipv6 networks - openvpn must be installed with --client-ipv6 option.
  push_routes_elb: [] # list of DNS names for resolve and update openvpn 'push routes' with changing IP addresses.
    # - myloadbalancer.example.com
    # - example-elb.example.com
  push_routes_elb_path: "/etc/openvpn/server/ccd/DEFAULT" # path to the file with the updatable routes
  # PAM and LDAP authentication
  pam:
    enabled: false # relies on `openvpn-plugin-auth-pam.so` which is bundled with OpenVPN server for Debian
    module_path: /usr/lib/x86_64-linux-gnu/openvpn/plugins/openvpn-plugin-auth-pam.so # use `dpkg -L openvpn | grep '\bpam\b'` to discover the path
    config_template: openvpn.pam.j2 # allow override of PAM config template
  ldap:
    enabled: false # if true we assume the pam_ldap role is also being used on this server
    config_template: openvpn.pam.ldap.j2 # allow override of PAM config template for LDAP
    endpoints: "{{ pam_ldap.endpoints | default('[]') }}"
    lookup_base: "{{ pam_ldap.lookup_base | default('') }}"
    lookup_filter: "|(objectClass=inetOrgPerson)" # LDAP filter to apply to lookups
    login_attribute: uid # the LDAP attribute to check the OpenVPN username against
    group_base: "" # e.g. ou=Groups,dc=example,dc=com
    group_dn: [] # restrict to specific groups:
      # - cn=admins,ou=Groups,dc=example,dc=com
      # - cn=developers,ou=Groups,dc=example,dc=com
    group_attribute: memberUid # the LDAP group attribute to check the OpenVPN username against
    ssl_certificate: "{{ pam_ldap.ssl_certificate | default('') }}"
    ssl_certificate_check: "{{ pam_ldap.ssl_certificate_check | default(true) }}"
  auth_user_pass: false # enforce authorisation with a username and password - desired for LDAP authentication

```

<!--ENDROLEVARS-->
