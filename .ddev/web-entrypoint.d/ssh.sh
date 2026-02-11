#!/bin/sh
set -e
sudo /usr/sbin/sshd
exec "$@"
