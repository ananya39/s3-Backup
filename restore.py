
import os
import json
import subprocess
import logging

# Load config
with open("config.json") as f:
    config = json.load(f)

restore_dir = config["directory_to_backup"]  # Same as backup dir
bucket = config["s3_bucket"]
prefix = config["s3_prefix"]
log_file = config["log_file"]

# Create log directory if not exists
os.makedirs(os.path.dirname(log_file), exist_ok=True)

# Setup logging
logging.basicConfig(filename=log_file, level=logging.INFO, format="%(asctime)s - %(message)s")


def restore():
    s3_path = f"s3://{bucket}/{prefix}"
    
    # Run aws s3 sync to restore
    result = subprocess.run(
        ["aws", "s3", "sync", s3_path, restore_dir],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        logging.info("Restore successful!")
        print(" Restore completed successfully!")
    else:
        logging.error("Restore failed: " + result.stderr)
        print(" Restore failed. Check log for details.")

restore()
