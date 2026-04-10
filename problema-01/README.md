# 🛡️ DepHunter

**DepHunter** is a dependency analysis tool developed for the **Problem Solving III (2026.1)** course at Unipampa. Our goal is to identify "zombie packages" (unused), "ghost packages"(used but not declared) and outdated dependencies in Python projects.

---

## 🚀 Features (Planned)
- [X] **Ingestion:** Upload and extraction of projects in `.zip` format.
- [X] **Parsing:** Identification of libraries within `requirements.txt` or `pyproject.toml`.
- [X] **Analysis:** Version analysis to detect ghost, zombie, or outdated dependencies.
- [X] **Report:** Generation of reports containing information derived from the analysis.

## 🛠️ Setup
* **Language:** [Python 3.13](https://www.python.org/)
* **Package Manager:** [uv](https://docs.astral.sh/uv/)
* **Environment:** VSCode / PyCharm

---

## 📦 Running the Project Locally

### 1. Clone the repository

Open your terminal and run:
```bash
git clone https://gitlab.unipampa.edu.br/ales/rp-iii-2026.1/grupo-02.git
```

### 2. Sync the environment

```bash
uv sync
```

### 3. Activate the virtual environment

- **Linux/Mac (Bash/Zsh):**
```bash
source .venv/bin/activate
```
- **Windows (PowerShell):**
```bash
.venv\Scripts\activate
```