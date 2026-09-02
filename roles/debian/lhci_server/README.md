# LHCI Server

Configures a Docker container running LHCI Server, with sqlite as the backend.

## Requirements

The instance it is running on must have:
- Docker
- The Python Docker SDK

By default, the role takes care of installing those if needed, but the behaviour can be turned off if they are already provided by other means.

## Security and limitations

The LHCI server only allows for basic access and permissions. You can read more at https://googlechrome.github.io/lighthouse-ci/docs/server.html#security but in short:

- anyone can view data (optionnally protected by Basic Auth)
- anyone can create a new project
- the `build_token` of a given project gives right to upload reports for the project
- the `admin_token` of a given project gives right to update a project (name, main branch) or delete it

These tokens are generated when creating a new project, and can only be re-generated with access to the server itself.

Additionally, there's no SSL support built-in the server.

Additional access restrictions can be achieved by firewalling and proxying it behind eg Nginx.

## Resetting build and admin tokens

If the tokens for a project got lost, the only way to retrieve them is through the server itself. On the Docker host:
1. Locate the running container with `docker ps`
2. Connect to it: `docker exec -it 25c53bd87799 /bin/sh`
3. Invoke the wizard and follow the prompts: `lhci wizard --config /home/node/lhcirc.yml`

<!--ROLEVARS-->
## Default variables
```yaml
lhci_server:
  # Port to expose the LHCI server on. Make sure this port is not already in use on the host machine.
  port: 9001
  # Base name for the container. Used if several servers are running on the same host.
  name: "example"
  # Basic auth built-in authentication for the LHCI server.
  basic_auth:
    username: ""
    password: ""
  # This is used to backup the SQLite database of the LHCI server.
  backup:
    # Directory on the host machine to store the backups. Make sure this directory exists and is writable by the user running the container.
    dir: "/home/{{ user_deploy.username }}/backups/lhci-server/{{ lhci_server.name }}"
    # Timer schedule for the backup. See https://www.freedesktop.org/software/systemd/man/systemd.time.html
    schedule: "*-*-* 00:00:00"
  # User to run the LHCI server as. This user must exist on the host machine and have permission to run Docker commands.
  user:
    username: "{{ user_deploy.username }}"
    group: "{{ user_deploy.username }}"
  # Temp dir for building the server.
  build_dir: "/var/tmp/ce-provision-lhci-server-build"
  # Whether to install Docker on the host machine. If set to false, it is assumed that Docker is already installed and configured.
  install_docker: true

```

<!--ENDROLEVARS-->
