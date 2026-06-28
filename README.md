# 🚀 Project Setup & Usage Guide

## 🎮 About This Project

This project is an ETL pipeline powered by the [Riot Games API](https://developer.riotgames.com/) that extracts champion mastery data across players of varying ranks, transforms it, and loads it into a PostgreSQL database for analysis.

The core hypothesis: **higher-ranked players tend to maintain a smaller, more focused champion pool — and can sustain a 55%+ win rate doing so.** This pipeline provides the data foundation to explore and validate that relationship.

---

Welcome! This guide will get you up and running quickly. Follow the steps below for your operating system.

---

## 📦 Prerequisites

Before you begin, make sure you have the following installed:

- [Python 3.8+](https://www.python.org/downloads/)
- `pip` (comes bundled with Python)

---

## 🐍 Setting Up Your Virtual Environment

A virtual environment is an isolated workspace for your project's dependencies — think of it as a dedicated toolbox so your tools don't clash with other projects.

### macOS / Linux

```bash
# Create the virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate
```

### Windows

```powershell
# Create the virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate
```

> ✅ You'll know it's active when you see `(.venv)` at the start of your terminal prompt.

---

## 📥 Installing Dependencies

Once your virtual environment is active, install the project dependencies:

```bash
pip install -r requirements.txt
```

> 💡 Make sure you always activate your virtual environment before installing packages or running the project.

---

## ▶️ Running the Project

With your virtual environment active:

```bash
python main.py
```

---

## 🔍 Generating a Flake8 HTML Report

[Flake8](https://flake8.pycqa.org/) checks your code for style issues and errors. The HTML report gives you a clean, readable view of any findings.

**Step 1 — Install the required plugin** *(if not already in `requirements.txt`)*:

```bash
pip install flake8 flake8-html
```

**Step 2 — Run the report**:

```bash
flake8 --format=html --htmldir=reports/flake8 .
```

**Step 3 — Open the report**:

### macOS / Linux

```bash
open reports/flake8/index.html
```

### Windows

```powershell
start reports/flake8/index.html
```

> 📁 The report will be saved to `reports/flake8/index.html`. You can open it in any browser.

---

## 🛑 Deactivating the Virtual Environment

When you're done working, deactivate the virtual environment:

```bash
deactivate
```

---

## 🗂️ Project Structure (for reference)

```
project-root/
├── .venv/               # Virtual environment (do not commit)
├── reports/
│   └── flake8/          # Generated flake8 HTML report
├── main.py              # Project entry point
├── requirements.txt     # Project dependencies
└── README.md            # You are here 📍
```

> ⚠️ Make sure `.venv/` is listed in your `.gitignore` so it doesn't get committed to version control.