# AGENTS.md - ce-provision

## Project Overview
Ansible-based infrastructure provisioning toolkit for Debian servers. Supports AWS and Scaleway cloud providers. Used with CI/CD pipelines (GitLab CI, Jenkins).

## Key Directories
```
ce-provision/
├── roles/
│   ├── debian/          # 70+ server configuration roles
│   ├── aws/             # AWS infrastructure roles
│   ├── scaleway/        # Scaleway cloud roles
│   ├── _meta/           # Meta-roles grouping individual roles
│   ├── _init/           # Initialization roles
│   └── _exit/           # Cleanup/exit roles
├── plays/               # Pre-built playbooks
├── scripts/             # Wrapper scripts
├── config/              # Configuration templates
├── templates/           # Jinja2 templates
├── files/               # Static files for roles
├── plugins/             # Ansible plugins
├── modules/             # Ansible modules
├── build/               # Build artifacts
├── install/             # Installation scripts
└── docs/                # Documentation
```

### Debian Roles (roles/debian/)
Server configuration roles including:
- **Web servers**: nginx, apache, varnish_config
- **Databases**: mysql_client, mysql_server_mariadb, mysql_server_oracle_ce
- **CI/CD**: gitlab, gitlab_runner, jenkins, ansible, ansible_galaxy
- **Monitoring**: collectd, wazuh, yace_exporter, aws_cloudwatch_agent
- **Security**: firewall_config, apparmor, gpg_key, ssl certificates
- **Containers**: docker_ce, docker_registry
- **Utilities**: vim, bash, locales, ntp, ssh_config
- **Cloud tools**: aws_cli, aws_efs_client, aws_ssm_agent
- **Applications**: mailpit, mattermost, jitsi, ldap_server, litellm, lhci

### AWS Roles (roles/aws/)
Infrastructure roles including:
- **Networking**: aws_vpc, aws_vpc_subnet, aws_vpc_route, aws_security_groups
- **Compute**: aws_ec2_with_eip, aws_ec2_autoscale_cluster, aws_ami
- **Storage**: aws_s3_bucket, aws_efs, aws_backup
- **Database**: aws_rds, aws_elasticache
- **IAM**: aws_iam_role, aws_iam_user, aws_iam_saml, aws_credentials
- **Other**: aws_lambda, aws_cloudfront_distribution, aws_opensearch, aws_ses, aws_sns

### Scaleway Roles (roles/scaleway/)
- scaleway_instance_cpu - CPU instance provisioning
- scaleway_instance_template - Instance templates
- scaleway_flexible_ip - Flexible IP management
- scaleway_vpc - VPC and networking
- scaleway_security_group - Security groups and rules
- scaleway_projects - Project management
- scaleway_credentials - Credential management
- scaleway_network_info - Network information gathering
- scaleway_legacy_zones - Legacy zone handling

### Playbooks (plays/)
- `controller/` - Controller server setup
- `deploy/` - Deployment playbooks
- `aws_account/` - AWS account provisioning
- `aws_ec2_standalone/` - Standalone EC2 instances
- `aws_asg/` - Auto Scaling Groups
- `scaleway_account/` - Scaleway account setup
- `scaleway_cpu_standalone/` - Standalone Scaleway CPU instances
- `launcher/` - Launcher configurations

## Conventions

### Variable Naming
- Role variables prefixed with `_` (e.g., `_env_type`, `_aws_profile`)
- Meta-roles prefixed with `_` (e.g., `_meta`, `_init`, `_exit`)
- Uses `hash_behaviour = merge` for variable overrides

### Ansible Configuration
- Config file: `ansible.cfg`
- Custom plugin paths in `plugins/` and `modules/`
- SOPS for secrets management (`community.sops.sops` plugin)
- SSH pipelining enabled for performance
- Custom callback plugins for logging

### Role Structure
```
roles/<category>/<role_name>/
├── tasks/main.yml       # Main tasks
├── handlers/main.yml    # Handlers
├── templates/           # Jinja2 templates
├── files/               # Static files
├── defaults/main.yml    # Default variables
├── meta/main.yml        # Role metadata
└── README.md            # Role documentation
```

## Common Commands

### Linting
```bash
# Lint all roles
ansible-lint --show-relpath roles
yamllint roles

# Lint specific playbook
ansible-lint plays/deploy/deploy.yml
```

### Installation
```bash
# Install ce-provision
./install.sh --version 2.x --user controller

# Install to custom location
./install.sh --version 2.x --user <username> --path <custom-path>
```

### Provisioning
```bash
# Run provision script
./scripts/provision.sh \
  --repo <git-url> \
  --branch <branch> \
  --playbook <path-to-playbook>

# With extra variables
./scripts/provision.sh \
  --repo <git-url> \
  --branch <branch> \
  --playbook <path> \
  --ansible-extra-vars "_env_type=production"

# Dry run (check mode)
./scripts/provision.sh \
  --repo <git-url> \
  --branch <branch> \
  --playbook <path> \
  --dry-run

# Lint playbooks without executing
./scripts/provision.sh \
  --repo <git-url> \
  --branch <branch> \
  --playbook <path> \
  --lint

# Run playbooks in parallel
./scripts/provision.sh \
  --repo <git-url> \
  --branch <branch> \
  --playbook <directory> \
  --parallel
```

### Testing
```bash
# Run CI validation playbooks
ansible-playbook plays/<name>/ci.yml --check

# Test with verbose output
./scripts/provision.sh --verbose ...
```

## Required Variables

### Global
- `_env_type` - Environment type (development, staging, production)

### AWS
- `_aws_profile` - AWS credential profile name
- `_aws_region` - AWS region (e.g., eu-west-1)
- `_aws_resource_name` - Resource naming prefix
- `_aws_tags` - Tags to apply to resources

### Scaleway
- `_init_scaleway_profile` - Scaleway profile name
- `_init_scaleway_region` - Scaleway region (e.g., fr-par)
- `_init_scaleway_resource_name` - Resource naming prefix
- `_init_scaleway_tags` - Tags to apply to resources

### Common
- `_git_repo` - Git repository URL
- `_git_branch` - Branch to deploy
- `_deploy_user` - User for deployment
- `_ssh_keys` - SSH public keys to authorize

## Script Options (provision.sh)

| Option | Description |
|--------|-------------|
| `--repo` | Git repository URL (mandatory) |
| `--branch` | Branch to provision (mandatory) |
| `--playbook` | Path to playbook within repo (mandatory) |
| `--ansible-extra-vars` | Extra variables for ansible-playbook |
| `--ansible-path` | Custom path to Ansible binaries |
| `--python-interpreter` | Set Python interpreter manually |
| `--workspace` | Existing local clone of repo (skip cloning) |
| `--user` | Linux user executing script (default: controller) |
| `--absolute-playbook-path` | Don't prepend workspace to playbook path |
| `--force` | Skip md5 checks on playbooks |
| `--dry-run` | Run in check mode (no changes) |
| `--list-tasks` | List tasks without executing |
| `--verbose` | Enable detailed output |
| `--own-branch` | Branch for main stack repository |
| `--config-branch` | Branch for config repository |
| `--boto-profile` | AWS profile to export |
| `--scaleway-profile` | Scaleway profile to export |
| `--parallel` | Run playbooks in parallel |
| `--lint` | Run ansible-lint instead of executing |
| `--tags` | Run only specific tags |

## Testing & CI

### GitLab CI
- Runs `ansible-lint` and `yamllint` on merge requests
- Test playbooks in `plays/*/ci.yml` for CI validation
- Configuration in `.gitlab-ci.yml`

### Local Testing
```bash
# Validate syntax
ansible-playbook <playbook> --syntax-check

# Run in check mode
ansible-playbook <playbook> --check

# Run with limited hosts
ansible-playbook <playbook> --limit <host-pattern>
```

## Notes

### Requirements
- Debian Bullseye (11) or later
- Python 3.8+
- Ansible 2.12+
- Default controller user: `controller`

### Security
- Uses SOPS for encrypted secrets
- SSH key-based authentication
- Security groups and firewall configuration
- Regular security updates via `apt_unattended_upgrades`

### Performance
- SSH pipelining enabled
- Fact caching configured
- Parallel execution supported via `--parallel`

### Common Patterns
- Roles are composable and can be combined in playbooks
- Variables can be overridden at multiple levels (defaults, vars, extra-vars)
- Templates use Jinja2 with customizable variables
- Handlers ensure idempotent operations

### Troubleshooting
```bash
# Enable verbose output
./scripts/provision.sh --verbose ...

# Check Ansible configuration
ansible --version
ansible-config dump

# Test connectivity
ansible <host> -m ping

# Debug variables
ansible-playbook <playbook> -e "debug_vars=true" --check
```
