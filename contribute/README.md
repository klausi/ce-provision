# Contribute

## Documentation
This project uses [DDEV](https://ddev.com/) to create containers which allow for local testing of Ansible roles and other code. To get started [install DDEV](https://docs.ddev.com/en/stable/users/install/ddev-installation/) and its [system requirements](https://docs.ddev.com/en/stable/#system-requirements), then:

```shell
# Go to the directory you want to work on ce-provision
cd ~
# Clone ce-provision
git clone git@gitlab.com:code-enigma/ce-provision.git
# Start DDEV
ddev start
```

This will:
* install a `controller` user and [Python](https://www.python.org/) on the standard DDEV `web` container
* install and enable SSHD on the `web` container, so other containers can connect to it
* create a new Debian container, with a `controller` user, [Python](https://www.python.org/) and [Ansible](https://docs.ansible.com/) installed
* mount this repository at `/home/controller/ce-provision` in the new `controller` container

You will then need to:
* copy your SSH *public* key to `/home/controller/.ssh/authorized_keys` on the `web` container
* copy your corresponding SSH *private* key to `/home/controller/.ssh/` on the `controller` container
* ensure permissions on both are `chmod 600`

## Working with Ansible Galaxy collections
