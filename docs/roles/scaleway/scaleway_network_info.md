# Scaleway network info
Returns information about the current network.

Because there is no native Ansible support for these API calls yet, we use the Scaleway CLI. It is a hard dependency for this role.

Note - currently not available, see: https://github.com/ansible-collections/community.general/issues/11361
Always returns organizational data, which some roles will need:
* `_scaleway_organization` - full set of organization data for this organization in Scaleway
* `_scaleway_organization_id` - just the ID of the organization

Always sets a list of Scaleway projects in an account and their names in a separate variable:
* `_scaleway_project_list` - this is a list of dictionaries, each one containing the information for a project
* `_scaleway_project_names` - this is just a list of existing project names only

Optionally returns the ID and a list of associated VPCs if the `project_name` variable is defined:
* `_scaleway_project_id` - the ID of the named project
* `_scaleway_vpc_list` - this is a list of dictionaries, each one containing the information for a VPC in the named project
* `_scaleway_vpc_names` - this is just a list of existing VPC names only

Optionally also sets the ID of the VPC, if the `vpc_name` variable is defined:
* `_scaleway_vpc_id` - the ID of the named VPC

And if a VPC ID is available, it will also retrieve private network information for the selected VPC:
* `_scaleway_network_list` - this is a list of dictionaries, each one containing the information for a private network
* `_scaleway_network_names` - this is just a list of existing network names only

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
scaleway_network_info:
  client_bin: "{{ _init_scaleway_client_bin }}"  # see _init defaults for _init_scaleway_client_bin
  region: "{{ _init_scaleway_region }}"
  #project_name: example
  #vpc_name: example

```

<!--ENDROLEVARS-->
