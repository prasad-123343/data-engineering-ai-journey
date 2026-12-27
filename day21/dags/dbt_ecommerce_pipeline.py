from datetime import timedelta

import pendulum
from airflow import DAG
from airflow.providers.ssh.operators.ssh import SSHOperator


default_args = {
    "owner": "data-engineering",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="day21_ecommerce_dbt_pipeline",
    description="Orchestrate the e-commerce dbt transformation pipeline",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    schedule=None,
    catchup=False,
    default_args=default_args,
    tags=["day21", "dbt", "ecommerce"],
) as dag:

    dbt_debug = SSHOperator(
        task_id="dbt_debug",
        ssh_conn_id="day21_dbt_ssh",
        command=(
            "cd /dbt/ecommerce_dbt && "
            "dbt debug --profiles-dir /home/dbtuser/.dbt"
        ),
        cmd_timeout=120,
        get_pty=False,
    )

    dbt_build = SSHOperator(
        task_id="dbt_build",
        ssh_conn_id="day21_dbt_ssh",
        command=(
            "cd /dbt/ecommerce_dbt && "
            "dbt build --profiles-dir /home/dbtuser/.dbt"
        ),
        cmd_timeout=600,
        get_pty=False,
    )

    dbt_debug >> dbt_build
