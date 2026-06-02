<div align="center">
  <h1>🛡️ DepHunter</h1>
  <p><strong>Dependency Integrity Auditor and Static Analyzer for Python Ecosystems</strong></p>

  [![Build Status](https://img.shields.io/badge/build-passing-brightgreen)](#)
  [![Version](https://img.shields.io/badge/version-1.0.0-blue)](#)
  [![Python](https://img.shields.io/badge/python-3.13+-blue)](#)
</div>

<br>

> **The end of *"It works on my machine"*** and giant Docker images. DepHunter guarantees perfect synchronization between your source code (imports) and your configuration files (e.g., `requirements.txt`, `pyproject.toml`), solving critical infrastructure, CI/CD pipeline issues, and eliminating false positives.

---

## 📑 Table of Contents

- [The 4 Pillars](#-the-4-pillars)
- [Architecture & Under the Hood](#-architecture--under-the-hood)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Detailed Documentation](#-detailed-documentation)
- [License](#-license)

---

## 🏛 The 4 Pillars

DepHunter is built on four core functionalities to keep your codebase lean, secure, and production-ready:

1. 🧟 **Zombie Analyzer**
   Finds dependencies declared in your configuration files but *never used* in your code. This is dead weight that inflates your cloud costs and increases your attack surface.
   > *Utilizes $O(1)$ set difference for lightning-fast analysis.*

2. 👻 **Ghost Analyzer**
   Detects packages that are imported in your code but *forgotten* in your configurations. These are invisible threats that cause dreaded `ModuleNotFoundError` crashes in production.
   > *Performs forensic tracking, listing the exact file paths of the infraction.*

3. 🛡️ **Native Filter & Anti-Shadowing**
   Intelligently suppresses Python standard libraries (`stdlib`) from analysis and protects your project against "Shadowing" — detecting when local modules created by developers block PyPI packages of the same name.

4. 🌐 **Universal Normalizer (PEP 503)**
   Translates and standardizes package names by handling capital letters, dashes versus underscores, and complex namespaces. This guarantees precise mathematical resolution without false alarms.

---

## ⚙️ Architecture & Under the Hood

DepHunter uses a **stateless pipeline** design aimed at high performance and scalability:

- **Phase 1: Ingestion** - Recursively scans the project structure, skipping configured directories (e.g., `.venv`, `.git`) to ensure a lightweight footprint.
- **Phase 2: Parsing (AST)** - Employs Python's Abstract Syntax Tree (AST) to statically extract all imports without needing to execute the code.
- **Phase 3: Analysis ($O(1)$)** - Leverages optimized set operations in memory. By cross-referencing sets of declared dependencies vs. used dependencies in $O(1)$ time complexity, DepHunter can analyze massive monorepos in milliseconds.

---

## 📦 Installation

DepHunter is optimized for Python 3.13+ and uses [`uv`](https://docs.astral.sh/uv/) as its modern package manager.

```bash
# 1. Clone the repository
git clone https://gitlab.unipampa.edu.br/ales/rp-iii-2026.1/grupo-02.git dephunter
cd dephunter

# 2. Sync the environment using uv
uv sync

# 3. Activate the virtual environment
# Linux/Mac (Bash/Zsh):
source .venv/bin/activate
# Windows (PowerShell):
.venv\Scripts\activate
```

---

## 🚀 Quick Start

DepHunter provides a highly interactive and robust Streamlit graphical interface.

To start the analysis engine locally:
```bash
streamlit run app.py
```
> After running the command, your browser will open the DepHunter GUI. Just upload your project ZIP file, and let the hunt begin!

---

## 📚 Detailed Documentation

The following documentation presents the core pillars, technical decisions, and guidelines that drove DepHunter's development. Check out our Wiki for more:

* 🏠 **[Wiki Home]([Home](https://github.com/rodrigothoma/dephunter/wiki)):** The main portal and comprehensive overview of the DepHunter project documentation.
* 👤 **[User Stories]([User-Stories-DepHunter](https://github.com/rodrigothoma/dephunter/wiki/User-Stories-DepHunter)):** The agile requirements (US01 to US07) that defined the tool's features and scope.
* ⚙️ **[Functional Requirements]([Functional-Requirements-DepHunter](https://github.com/rodrigothoma/dephunter/wiki/Functional-Requirements-DepHunter)):** The specific technical actions, expected outcomes, and engine behaviors.
* ⚖️ **[Implementation Rules]([Implementation-Rules-DepHunter](https://github.com/rodrigothoma/dephunter/wiki/Implementation-Rules-DepHunter)):** The technical, architectural, and integration constraints (e.g., PyPI API integration, procedural paradigm enforcement) required by the project.
* 🧠 **[Key Concepts]([Key-Concepts-DepHunter](https://github.com/rodrigothoma/dephunter/wiki/Key-Concepts-DepHunter)):** The foundational Software Engineering principles and theories applied in building this static analysis solution.

---
