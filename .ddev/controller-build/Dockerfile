FROM debian:bookworm-slim

# Prepare image
RUN apt-get update && \
    apt-get install -y -o Dpkg::Options::="--force-confnew" zsh python3-venv python3-pymysql sudo ssh vim
RUN chmod +r /etc/ssh/ssh_host_*_key

# Set local username
ARG CONTROLLER_USER=controller

# Create user
RUN <<EOT bash
  if /usr/bin/id "${CONTROLLER_USER}" >/dev/null 2>&1; then
    /usr/bin/echo "The user named ${CONTROLLER_USER} already exists. Skipping."
  else
  # User not found so let's create them.
    /usr/bin/echo "Create user named ${CONTROLLER_USER}."
    /usr/sbin/useradd -s /bin/bash "${CONTROLLER_USER}"
    /usr/bin/echo "$CONTROLLER_USER":"${CONTROLLER_USER}" | chpasswd -m
    /usr/bin/install -m 755 -o "$CONTROLLER_USER" -g "$CONTROLLER_USER" -d /home/"$CONTROLLER_USER"
    /usr/bin/install -m 700 -o "$CONTROLLER_USER" -g "$CONTROLLER_USER" -d /home/"$CONTROLLER_USER"/.ssh
    /usr/bin/echo root:"$CONTROLLER_USER" | chpasswd -m
    /usr/bin/echo "$CONTROLLER_USER ALL=(ALL) NOPASSWD: ALL" > /etc/sudoers.d/"$CONTROLLER_USER"
    /usr/bin/chmod 0440 /etc/sudoers.d/"$CONTROLLER_USER"
  fi
EOT
COPY --chown=$CONTROLLER_USER:$CONTROLLER_USER ./id_* /home/$CONTROLLER_USER/.ssh/

# Install Ansible
USER $CONTROLLER_USER
RUN \
  python3 -m venv /home/$CONTROLLER_USER/ansible && \
  /home/$CONTROLLER_USER/ansible/bin/pip3 install ansible netaddr boto3 && \
  /home/$CONTROLLER_USER/ansible/bin/ansible-galaxy collection install ansible.posix --force
COPY --chown=$CONTROLLER_USER:$CONTROLLER_USER ./ansible.cfg /home/$CONTROLLER_USER/ansible.cfg

# Place bash profile script to set up $PATH and start directory
COPY --chown=$CONTROLLER_USER:$CONTROLLER_USER ./.bash_profile /home/$CONTROLLER_USER/

# Switch back to root for ddev tasks
USER root
