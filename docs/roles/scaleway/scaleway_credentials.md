# Scaleway credentials
Simple role generating credentials "profiles" in users `$HOME/.config/scw/config.yaml`.

<!--TOC-->
<!--ENDTOC-->


<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_credentials:
  - user: controller
    profiles:
      - name: profile1
        access_key_id: XXX
        secret_access_key: XXXX
        organization_id: XXXX
      - name: example
        access_key_id: XXX
        secret_access_key: XXXX
        organization_id: XXXX
  - user: root
    profiles:
      - name: another
        access_key_id: XXX
        secret_access_key: XXXX
        organization_id: XXXX
      - name: profile2
        access_key_id: XXX
        secret_access_key: XXXX
        organization_id: XXXX

```

<!--ENDROLEVARS-->
