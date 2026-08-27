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
<!--ENDROLEVARS-->
