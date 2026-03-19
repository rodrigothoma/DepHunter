# 🎯 DepHunter

O **DepHunter** é uma ferramenta de análise de dependências desenvolvida para a disciplina de **Resolução de Problemas III (2026.1)** na Unipampa. Nosso objetivo é identificar "pacotes zumbis" (não utilizados) e dependências desatualizadas em projetos Python.

---

## 🚀 Funcionalidades (Planejadas)
- [ ] **Ingestion:** Upload e descompressão de projetos em formato `.zip`.
- [ ] **Parsing:** Identificação de bibliotecas no `requirements.txt` ou `pyproject.toml`.
- [ ] **Analysis:** Análise de versões para identificar utilização de dependências fantasmas, zumbis ou desatualizadas.
- [ ] **Report:** Geração de um relatório que contém as informações provenientes da análise.

## 🛠️ Setup
* **Linguagem:** [Python 3.13](https://www.python.org/)
* **Gerenciador:** [uv](https://docs.astral.sh/uv/)
* **Ambiente:** VSCode/PyCharm

---

## 📦 Como rodar o projeto localmente

### 1. Clone o repositório
Abra o terminal e rode:
```bash
git clone [https://gitlab.unipampa.edu.br/ales/rp-iii-2026.1/grupo-02.git](https://gitlab.unipampa.edu.br/ales/rp-iii-2026.1/grupo-02.git)
cd dephunter
```

### 2. Sincronize o ambiente
```bash
uv sync
```

### 3. Ative o ambiente virtual
```bash
source .venv/bin/activate   (ou o que aparecer no seu terminal para ativar)
```
