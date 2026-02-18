# Contribute

## Documentation
This project uses [DDEV](https://ddev.com/) to create containers which allow for local testing of Ansible roles and other code. To get started [install DDEV](https://docs.ddev.com/en/stable/users/install/ddev-installation/) and its [system requirements](https://docs.ddev.com/en/stable/#system-requirements). Then you can clone the repository like this:

```shell
# Clone ce-provision into ~/ce-provision
cd ~
git clone git@gitlab.com:code-enigma/ce-provision.git
```

Then you need to clone a `ce-provision` config into your workspace. There are a few models to choose from in our GitLab account, probably the best one is `ce-provision-config-example`. You can clone that like this:

```shell
# Move to ce-provision directory and fetch a config repo
cd ce-provision
git clone git@gitlab.com:code-enigma/ce-provision-config-example.git config
```

Once the repos are in place you can set up DDEV. The `Dockerfile` for the new `controller` container will automatically:
* copy any `id_*` file it finds in `.ddev/controller-build` into `/home/controller/.ssh` on the `controller` container
* copy any `id_*.pub` file it finds in `.ddev/web-build` into `/home/controller/.ssh/authorized_keys` on the `web` container

For this behaviour to work you need to copy your SSH keys to correct locations, for example:

```shell
# Private key for the controller
cp ~/.ssh/id_rsa ~/ce-provision/.ddev/controller-build/
# Public key for the web container
cp ~/.ssh/id_rsa.pub ~/ce-provision/.ddev/web-build/
```

We recommend you create a key especially for the SSH connection between these two containers. It can be named anything as long as it begins with `id_`. **Please ensure you only provide a single public key in the `web-build` directory, or the container will fail to build.**

**IMPORTANT: take care not to accidentally commit an SSH private key to a repository, `.gitignore` will disregard anything named `id_*` but if you use another name then the `Dockerfile` will not work and you will potentially disclose your private key!**

You also need to copy the `docker-compose` file for the `controller` container in place. To do this:

```shell
# Copy the docker-compose example file
cp ~/ce-provision/.ddev/example.docker-compose.controller.yaml ~/ce-provision/.ddev/docker-compose.controller.yaml
```

Default volumes will work out of the box, if you need more complex volumes you may edit this freely as it is ignored by Git. See below for more detail on working with Galaxy Collections, for an example.

You can now start DDEV like so:

```shell
ddev start
```

This will:
* install a `controller` user and [Python](https://www.python.org/) on the standard DDEV `web` container
* install and enable SSHD on the `web` container, so other containers can connect to it
* create a new Debian container, with a `controller` user, [Python](https://www.python.org/) and [Ansible](https://docs.ansible.com/) installed
* mount this repository at `/home/controller/ce-provision` in the new `controller` container

## Ansible config
There is an example `ansible.cfg` file in `.ddev/controller-build/ansible.cfg`. There is a post-start hook that copies the config file to the correct location, after that you can simply manipulate it on the host machine in the `ce-provision` project space. If you wish to update the `ansible.cfg` file that gets copied to containers to begin with, you need to edit the one at `.ddev/controller-build/ansible.cfg`.

## Using `ce-provision` in DDEV
To login to the `controller` container and use `ce-provision` simple execute this command:

```shell
ddev ssh -s controller -u controller
```

The bash profile for the `controller` user on that container should automatically load Ansible into `$PATH` and change you to the `/home/controller/ce-provision` directory, ready to go. Ensure you always execute Ansible commands from that directory, otherwise Ansible will not detect the correct `ansible.cfg` file. You can test your connection to the `web` container by simply executing `ssh web` - this should log you straight into the `web` container from the `controller` container, as long as you followed the SSHD set-up instructions above carefully.

To execute playbooks against the DDEV web container, which also runs Debian, you will need to set `hosts: web`. Here's a simple example playbook:

```yaml
---
- hosts: web
  tasks:
    - ansible.builtin.debug:
        msg: "Hello World!"
```

Ensure you have added `web` to your Ansible hosts file, our example is in the `ini` format in `config/hosts/hosts`:

```ini
[web]
web
```

Without that entry Ansible will stop with a `No hosts found` error

## Working with Ansible Galaxy collections
If you are developing Ansible modules and plugins that live in Ansible Galaxy, as most do, the easiest way to work with them is to override the volumes in the `.ddev/docker-compose.controller.yaml` file. Our standard `ansible.cfg` instructs Ansible to privilege the `/home/controller/ce-provision/galaxy/ansible_collections` directory for looking up Ansible Galaxy collections, and the `./galaxy` directory is ignored by Git, so you can play with this location safely. By way of an example, if I have checked out [the `community.general` collection](https://github.com/ansible-collections/community.general) into my home directory, and I want to modify it and test it within my `controller` container, I can do this in `docker-compose.controller.yaml`:

```yaml
    volumes:
      - type: bind
        source: /home/greg/community.general
        target: /home/controller/ce-provision/galaxy/ansible_collections/community/general
        consistency: cached
```

If I then run a `ddev restart` command, this will mount the Ansible Galaxy `community.general` collection in the right place for Ansible to pick it up, so if I make real time alterations to the checked out code in `/home/greg/community.general`, those changes will be immediately available to test in my container.

**IMPORTANT: take care not to push alterations to the `volumes` list back up to the main repository.**
