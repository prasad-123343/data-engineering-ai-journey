#!/bin/bash
set -e

if [ -z "${SSH_ORIGINAL_COMMAND:-}" ]; then
    echo "No remote command supplied."
    exit 1
fi

export DBT_ENV_SECRET_PASSWORD
DBT_ENV_SECRET_PASSWORD="$(cat /run/secrets/dbt_password)"

exec /bin/bash -c "$SSH_ORIGINAL_COMMAND"
