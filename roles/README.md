# Roles
Ansible roles and group of roles that constitute the deploy stack.

<!--TOC-->
<!--ENDTOC-->

## Required variables
All environments require the following variable to be set by CI or at the terminal command:
* `_env_type` - the type of environment, e.g. development, production, etc.

## Required variables for AWS roles
You must pass the following additional variables into an Ansible play before running it with ce-provision if you intend to use the AWS subset of roles:
* `_aws_profile` - the Boto3 profile to use
* `_aws_region` - the AWS region to act in
* `_aws_resource_name` - the name of the variables directory, which will match the Ansible host group created by the AWS discovery plugin
* `_aws_tags` - a dictionary of tags to apply to all infrastructure

Please also read carefully the AWS README file at `docs/roles/AWS.md`.

## Required variables for Scaleway roles
You must pass the following additional variables into an Ansible play before running it with ce-provision if you intend to use the Scaleway subset of roles:
* `_scaleway_profile` - the SCW CLI profile to use
* `_scaleway_region` - the Scaleway region to act in
* `_scaleway_project` - the Scaleway project in the target account
* `_scaleway_resource_name` - the name of the variables directory, which will match the Ansible host group created by the tag picked up by the Scaleway discovery plugin
* `_scaleway_tags` - a list of tags to apply to all infrastructure
* `_scaleway_client_bin` - the location of the Scaleway CLI on the controller

Please also read carefully the Scaleway README file at `docs/roles/Scaleway.md`.

### Limitations
At present the Scaleway Ansible modules do not support account and project orchestration, so the creation of certain things must necessarily be manual. We will be working with Scaleway and the `community.general` team to develop this.
