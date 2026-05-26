# LiteLLM
This role uses a Python virtual environment to install the LiteLLM AI management software.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
litellm:
  import_db: true  # whether or not to seed the LiteLLM db
  store_model_in_db: "True" # user in the systemd service
  packages:
    - name: litellm
    - name: litellm[proxy]
    - name: prisma
    - name: nodejs-bin
  # These are sensitive variables, use SOPS or similar to encrypt.
  master_key: ""
  db_user: ""
  db_password: ""
  db_host: ""
  db_name: ""

```

<!--ENDROLEVARS-->
