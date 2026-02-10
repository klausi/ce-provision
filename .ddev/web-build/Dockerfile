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
COPY ./id_*.pub /home/$CONTROLLER_USER/.ssh/authorized_keys
RUN chown $CONTROLLER_USER:$CONTROLLER_USER /home/"$CONTROLLER_USER"/.ssh/authorized_keys

# Defend against Sury key issues.
RUN ls -la /etc/apt/sources.list.d/
RUN curl -sSLo /tmp/debsuryorg-archive-keyring.deb https://packages.sury.org/debsuryorg-archive-keyring.deb
RUN dpkg -i /tmp/debsuryorg-archive-keyring.deb
RUN sh -c 'echo "deb [signed-by=/usr/share/keyrings/debsuryorg-archive-keyring.gpg] https://packages.sury.org/php/ $(lsb_release -sc) main" > /etc/apt/sources.list.d/php.list'

# Prepare for Ansible.
RUN apt-get update && \
    apt-get install -y -o Dpkg::Options::="--force-confnew" python3-dev python3-venv python3-pymysql openssh-server

# Install Ansible.
USER $CONTROLLER_USER
WORKDIR /home/$CONTROLLER_USER

RUN python3 -m venv ansible && \
    ./ansible/bin/pip3 install ansible netaddr boto3 && \
    ./ansible/bin/ansible-galaxy collection install ansible.posix --force

# Generate a default SSH key.
RUN ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519

# Switch back to root for ddev tasks
USER root

# Start SSHD.
RUN ssh-keygen -A
RUN mkdir -p /var/run/sshd
RUN mkdir -p /run/sshd
CMD ["/usr/sbin/sshd", "-D", "-e"]
#ENTRYPOINT service ssh restart && bash
