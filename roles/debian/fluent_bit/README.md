# Fluent-bit

## Description

Deploy [Fluent-bit](https://github.com/fluent/fluent-bit) using ansible.

### Requirements

Role expects to be provided with the following information:
* `fluentbit_main_config` - the main Fluent-bit configuration

### Example
Minimum Fluent-bit config that will send a test log, filter it, and output to stdout.

```yaml
fluentbit_main_config:
  service:
    flush: 5
    log_level: info

parsers:
    - name: json
      format: json
      time_key: time
      time_format: '%d/%b/%Y:%H:%M:%S %z'

  pipeline:
    inputs:
        - name: dummy
          dummy: '{"endpoint":"localhost", "value":"something"}'
          tag: dummy
    filters:
        - name: grep
          match: '*'
          logical_op: or
          regex:
            - value something
            - value error
    outputs:
        - name: stdout

```

For more details on setting up the Fluent-bit config, refer to official documentation:
https://docs.fluentbit.io/manual/installation/getting-started-with-fluent-bitexporter

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
# Default variables for Fluent-bit role

fluent_bit:
  repo_key_url: https://packages.fluentbit.io/fluentbit.key
  key_location: /usr/share/keyrings/fluentbit-keyring.asc
  apt_source: "deb [signed-by=/usr/share/keyrings/fluentbit-keyring.asc] https://packages.fluentbit.io/{{ ansible_distribution | lower }}/{{ ansible_distribution_release }} {{ ansible_distribution_release }} main"
  startup_command: /opt/fluent-bit/bin/fluent-bit -c /etc/fluent-bit/fluent-bit.yml
# This searches through AWS EC2 tags for a server based on the value of the Name key, and extracts it's private IP which can then be used by the Loki output for the target host.
  grafana_loki_host_tag_search: "*deploy*"
# This can be FQDN, public or private IP, but should be a private IP if possible. If FQDN/public IP is set, it requires additional SGs and iptables rules to be added.
# The role tasks should fetch this automatically based on the Name tag. But that can be overriden here, or the fetching can be adjusted via grafana_loki_host_tag_search var.
  loki_host: "{{ grafana_server_private_ip | default('localhost', true) }}" # https://docs.fluentbit.io/manual/data-pipeline/outputs/loki
  configuration: ""
  apt_origin: "n=${distro_codename},site=packages.fluentbit.io"

```

<!--ENDROLEVARS-->
