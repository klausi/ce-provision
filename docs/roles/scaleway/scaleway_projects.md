# Scaleway projects
A role to create one or more Projects in a Scaleway Organization. A Project in Scaleway is a logical grouping of infrastructure assets. Our default approach is to create a single project per logical application, for example `main-website`.

Because there is no native Ansible support for these API calls yet, we use the Scaleway CLI. It is a hard dependency for this role.

This variable is created by the role for later use and reference:
* `_scaleway_projects_created` - if the role created new projects, this is a list of their information

See the README for the `scaleway/scaleway_network_info` role, which is included by this role, for further available variables.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_projects:
  client_bin: "{{ _init_scaleway_client_bin }}"  # see _init defaults for _init_scaleway_client_bin
  projects:
    - project_name: example
      project_description: "Created by ce-provision and Ansible."
    - project_name: example2
      project_description: "Created by ce-provision and Ansible."

```

<!--ENDROLEVARS-->
