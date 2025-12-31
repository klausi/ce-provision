# Scaleway legacy regions
Curently many of the Ansible modules use a set of regions and zones that are no longer the Scaleway standard. This helper role converts standard Scaleway regions and zones into their legacy equivalent.

Sets the variable `_scaleway_legacy_zone` which can be used in other roles as necessary.

Note - this role can be retired once this issue is resolved: https://github.com/ansible-collections/community.general/issues/11351

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_legacy_zones:
  # See https://www.scaleway.com/en/developers/api/#regions-and-zones
  zone: fr-par-1

```

<!--ENDROLEVARS-->
