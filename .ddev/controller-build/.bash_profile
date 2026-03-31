# #ddev-generated
# To make this file active you can either
# cp bash_aliases.example .bash_aliases
# or ln -s bash_aliases.example .bash_aliases

alias ll="ls -lhA"
export PATH=$PATH:/home/controller/ansible/bin
cd ~/ce-provision || exit

# Pyenv setup.
export PYENV_ROOT="$HOME/.pyenv"
[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init - bash)"
