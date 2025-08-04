# 🛡️ Automated Backup & Restore to Amazon S3

This project implements a fully automated, reliable backup and restore system using **Amazon S3** as cloud storage. It provides two distinct solutions for handling automation, logging, and scheduled operations.

---

## 🚀 Solutions Implemented

### 🔹 1. Python + AWS CLI

- Developed Python scripts for both backup and restore operations
- Used a `config.json` file for flexible path and bucket configurations
- Implemented detailed logging using Python's `logging` module
- Scheduled execution using **Windows Task Scheduler** for automation

### 🔹 2. Rclone CLI

- Configured S3 access using `rclone config`
- Used `rclone sync` to handle both incremental backup and restore
- Created `.bat` files to trigger backup/restore processes
- Logging handled using `--log-file`
- Scheduled via **Windows Task Scheduler**

---

## 📌 Key Features

- ✅ **Incremental Backups**
- 🔁 **One-Step Restore**
- ⏰ **Automated Scheduling**
- 📋 **Log-Based Monitoring**
- ☁️ **Cloud Storage with Amazon S3**

---

## 🧰 Tech Stack

- **Python**
- **AWS CLI**
- **Rclone**
- **Task Scheduler**
- **Amazon S3**


---


