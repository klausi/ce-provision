# Scaleway Infrastructure
It is currently a prerequisite that you have the [Scaleway CLI](https://github.com/scaleway/scaleway-cli?tab=readme-ov-file#installation) installed on your controller, because the Ansible/Python support is not yet developed enough to handle all cases. You can install it with `ce-provision` directly by setting `ce_provision.scaleway_support: true` in your variables for your controller, assuming you built the controller with our installer and followed the set-up instructions thereafter.

These roles help you manage assets in Scaleway. Because these roles are Scaleway specific, you should not try to use them in a non-Scaleway environment. There are also some quite specific variables we expect to exist, specifically:

* `_init_scaleway_region`
* `_init_scaleway_profile`
* `_init_scaleway_resource_name`
* `_init_scaleway_tags`
* `_init_scaleway_client_bin`

## API key setup
You need to [create a policy](https://console.scaleway.com/iam/policies) and you need to have two Rules:
* Rule 1
  * Scope: `Organization`
  * Permission sets: `IAMManager`, `OrganizationManager`, `ProjectManager`
* Rule 2
  * Scope: `All current and future Projects`
  * Permission sets: `AllProductsFullAccess`

Obviously these permissions are wide open, if you know you only want to carry out limited activities feel free to tighten the permission sets accordingly, but if you want to be able to use all the Scaleway roles you will need full admin access for the API.

Then you need to [create an application](https://console.scaleway.com/iam/applications) and attach the policy under `Groups & Policies` after.

Then finally you can [generate an API key](https://console.scaleway.com/iam/api-keys), select `An application`, choose the application you just created and set the other parameters as you see fit.

## Typical layout
In your Scaleway Organization you can have multiple projects in which you operate. Our standard approach is to create a project per environment, i.e. `util`, `dev`, `stage` and `prod` (if all are applicable), but of course how you organise your infrastructure is entirely up to you. Then, within each project, we typically create a VPC (Virtual Private Cloud) and, within that, one or more Private Networks. [The two products are described well on this Scaleway FAQ page.](https://www.scaleway.com/en/vpc/)

Within a project all product options are available, so once your networking is in place you can begin to add infrastructure. We will usually build a 'deploy server' (an Ansible controller for deploying applications with `ce-deploy`) in the `util` project as a start. This will be a simple CPU instance with a fixed public IP address that we can use for code deployment orchestration.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
<!--ENDROLEVARS-->
