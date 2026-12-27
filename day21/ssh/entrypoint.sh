#!/bin/bash
set -e

if [ -z "${DBT_ENV_SECRET_PASSWORD:-}" ]; then
    echo "Database password is missing."
    exit 1
fi

mkdir -p /run/secrets
chmod 700 /run/secrets
chown dbtuser:dbtuser /run/secrets

printf '%s' "$DBT_ENV_SECRET_PASSWORD" > /run/secrets/dbt_password
chown dbtuser:dbtuser /run/secrets/dbt_password
chmod 600 /run/secrets/dbt_password

ssh-keygen -A
/usr/sbin/sshd

exec sleep infinity
