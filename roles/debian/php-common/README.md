# PHP common components

Installs and configures PHP core and required components.

<!--TOC-->
<!--ENDTOC-->

<!--ROLEVARS-->
## Default variables
```yaml
---
php:
  version:
    - 8.3  # see https://www.php.net/supported-versions.php
  apt_signed_by: https://packages.sury.org/php/apt.gpg
  apt_origin: "origin=deb.sury.org,codename=${distro_codename}" # used by apt_unattended_upgrades
  # Package is installed for all PHP versions.
  # Only provide the package name, not the PHP version suffix, for example:
  #   - pgsql
  additional_packages: []

```

<!--ENDROLEVARS-->
