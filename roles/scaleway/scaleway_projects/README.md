# Scaleway projects
A role to create one or more Projects in a Scaleway Organization. A Project in Scaleway is a logical grouping of infrastructure assets. Our default approach is to use projects to group infrastructure into environments, for example `util`, `dev`, `stage` and `prod`, but you can create as many projects as you like and organise yourself accordingly.

Because there is no native Ansible support for these API calls yet, we use the Scaleway CLI. It is a hard dependency for this role.

There are three useful variables registered by this role:
* `_scaleway_project_list` - this is a list of dictionaries, each one containing the information for a project
* `_scaleway_project_names` - this is just a list of existing project names only
* `_scaleway_projects_created` - if the role created new projects, this is a list of their information

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_projects:
  client_bin: "{{ _scaleway_client_bin }}"  # see _init defaults for _scaleway_client_bin
  projects:
    - project_name: example
      project_description: "Created by ce-provision and Ansible."
    - project_name: example2
      project_description: "Created by ce-provision and Ansible."

```

<!--ENDROLEVARS-->
