FROM debian:bookworm-slim

# Prepare image
RUN apt-get update && \
    apt-get install -y -o Dpkg::Options::="--force-confnew" zsh python3-venv python3-pymysql sudo ssh vim curl git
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

# Set up python environment.
USER $CONTROLLER_USER
ENV HOME="/home/$CONTROLLER_USER"
WORKDIR ${HOME}
RUN sudo apt install -y build-essential libssl-dev zlib1g-dev \
    libbz2-dev libreadline-dev libsqlite3-dev curl \
    libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
RUN git clone --depth=1 https://github.com/pyenv/pyenv.git .pyenv
ENV PYENV_ROOT="${HOME}/.pyenv"
ENV PATH="${PYENV_ROOT}/shims:${PYENV_ROOT}/bin:${PATH}"
ENV PYTHON_VERSION=3.12
RUN pyenv install ${PYTHON_VERSION}
RUN pyenv global ${PYTHON_VERSION}

# Install Ansible
USER $CONTROLLER_USER
RUN \
  python3 -m venv /home/$CONTROLLER_USER/ansible && \
  /home/$CONTROLLER_USER/ansible/bin/pip3 install ansible netaddr boto3 antsibull-nox && \
  /home/$CONTROLLER_USER/ansible/bin/ansible-galaxy collection install ansible.posix --force
COPY --chown=$CONTROLLER_USER:$CONTROLLER_USER ./ansible.cfg /home/$CONTROLLER_USER/ansible.cfg

# Place bash profile script to set up $PATH and start directory
COPY --chown=$CONTROLLER_USER:$CONTROLLER_USER ./.bash_profile /home/$CONTROLLER_USER/

# Switch back to root for ddev tasks
USER root
