import os
import json
import subprocess
import logging

with open("config.json") as f:
    config=json.load(f)

backup_dir = config["directory_to_backup"]
bucket = config["s3_bucket"]
prefix = config["s3_prefix"]
log_file = config["log_file"]

os.makedirs(os.path.dirname(log_file), exist_ok=True)
logging.basicConfig(filename=log_file, level=logging.INFO, format="%(asctime)s - %(message)s")


def backup():
    s3_path = f"s3://{bucket}/{prefix}"

    result = subprocess.run(
        ["aws", "s3", "sync", backup_dir, s3_path],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        logging.info(" Backup successful!")
    else:
        logging.error("Backup failed:" + result.stderr)

backup()

