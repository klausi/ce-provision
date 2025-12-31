# Scaleway flexible IP
Creates a public IP address in your Scaleway zone of choice.

Existing IP information is in `_scaleway_flexible_ip.scaleway_ip_info`. If an IP is created, information will be in `_scaleway_flexible_ip_new.scaleway_ip`.

In all cases, the IP address either looked up or created will be in the `_scaleway_flexible_ip_address` variable after the role has executed.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_flexible_ip:
  client_bin: "{{ _init_scaleway_client_bin }}"
  project_name: "{{ _init_scaleway_project }}"  # project-id will be determined automatically
  zone: "{{ _init_scaleway_region }}-1"
  state: present

```

<!--ENDROLEVARS-->
