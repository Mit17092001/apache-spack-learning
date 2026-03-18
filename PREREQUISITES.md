# 🟢 Essential Prerequisites for Data Engineering

Before diving into Big Data tools like Spark or Airflow, you need a solid foundation in these four pillars. 

---

## 1. 🐍 Python Programming (The Core)
Python is the "glue" of data engineering. You don't need to be a software developer, but you must be comfortable with:
- **Data Structures:** Lists, Dictionaries, Sets, and Tuples.
- **Control Flow:** Loops (`for`, `while`) and Conditional statements (`if/else`).
- **Functions & Modules:** Writing reusable code and importing libraries.
- **Libraries to Know:** 
  - `Pandas` (for small-scale data manipulation)
  - `JSON` (for handling API data)
  - `OS/Sys` (for file path management)

## 2. 📊 SQL (The Language of Data)
SQL is non-negotiable. You will use it every single day.
- **Basic Queries:** `SELECT`, `FROM`, `WHERE`, `ORDER BY`.
- **Joins:** `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`.
- **Aggregations:** `GROUP BY`, `HAVING`, `COUNT`, `SUM`, `AVG`.
- **Intermediate Concepts:** Subqueries, CTEs (Common Table Expressions), and Window Functions (`RANK`, `LEAD`, `LAG`).

## 3. 💻 Linux & Command Line (The Environment)
Most data infrastructure runs on Linux (Ubuntu/Debian).
- **Navigation:** `cd`, `ls`, `pwd`.
- **File Manipulation:** `mkdir`, `touch`, `cp`, `mv`, `rm`.
- **Permissions:** `chmod`, `chown`.
- **Environment Variables:** Setting up `PATH`, `JAVA_HOME`, etc.

## 4. 🔗 Version Control (Git)
In a professional setting, your pipeline code must be versioned.
- **Basics:** `git init`, `git add`, `git commit`.
- **Collaboration:** `git push`, `git pull`, `git clone`.
- **Branching:** `git branch`, `git merge` (Understanding the workflow).

---

## 🛠 Hardware & System Requirements
- **RAM:** Minimum 8GB (Spark is memory-intensive; 16GB is preferred).
- **Disk:** At least 20GB of free space for local datasets.
- **OS:** Linux (preferred) or macOS. If on Windows, use **WSL2**.

---

## ✅ Inventory Check (Your System)
- [x] **Python 3.x** (Installed: 3.10.12)
- [x] **PIP** (Installed: 25.3)
- [x] **Java (JDK)** (Installed: 21.0.10) - *Required for Spark*
- [ ] **Docker** (Optional but highly recommended for 2nd month)
- [ ] **Git** (Checking...)
