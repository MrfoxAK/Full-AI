# Full-AI

A long-term, project-oriented learning workspace for progressing from programming fundamentals to production-grade full-stack AI engineering.

## Learning objectives

- Build sound foundations in Python, mathematics, data, and software engineering.
- Train, evaluate, deploy, and monitor ML, deep-learning, and generative-AI systems.
- Design RAG, agentic, multimodal, full-stack, and production AI applications.
- Produce an evidence-backed portfolio through progressively harder projects.

## Curriculum and navigation

1. [Python](01_Python/README.md)
2. [Mathematics for AI](02_Mathematics/README.md)
3. [SQL and Databases](03_SQL_and_Databases/README.md)
4. [Data Science](04_Data_Science/README.md)
5. [Machine Learning](05_Machine_Learning/README.md)
6. [Deep Learning](06_Deep_Learning/README.md)
7. [Natural Language Processing](07_NLP/README.md)
8. [Computer Vision](08_Computer_Vision/README.md)
9. [Transformers and LLMs](09_Transformers_and_LLMs/README.md)
10. [Generative AI](10_Generative_AI/README.md)
11. [Retrieval-Augmented Generation](11_RAG/README.md)
12. [Agentic AI](12_Agentic_AI/README.md)
13. [Full-Stack AI](13_Full_Stack_AI/README.md)
14. [MLOps and Deployment](14_MLOps_and_Deployment/README.md)
15. [Interview Preparation](16_Interview_Preparation/README.md)
16. [Capstone Projects](15_Capstone_Projects/README.md)

Supporting guides: [Roadmap](ROADMAP.md) · [Progress](PROGRESS.md) · [Project Catalog](PROJECTS.md) · [Glossary](GLOSSARY.md) · [Documentation](documentation/README.md)

## Repository structure

Numbered directories contain the curriculum. `templates/` holds reusable starters, `shared_utils/` holds tested cross-project helpers, `scripts/` automates safe maintenance, and `documentation/` records conventions and setup.

## Technology stack

Python · Jupyter · SQL · NumPy · pandas · scikit-learn · PyTorch · Hugging Face · FastAPI · React/Next.js · Docker · GitHub Actions

## Prerequisites

- Git, Python 3.11+, and VS Code
- A terminal and willingness to learn by building
- Node.js and Docker only when later modules require them

## Environment setup

```powershell
# Windows PowerShell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

```bash
# Linux or macOS
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install module dependencies only while studying that module, for example `pip install -r 04_Data_Science/requirements.txt`. Copy `.env.example` to `.env`; never commit secrets.

## Learning methodology

Use the cycle **Theory → Examples → Coding → Practice → Assignment → Mini Project → Major Project → Evaluation → Documentation → Revision**. Keep solutions out of starter exercises until you have attempted them, test important behavior, and record what failed as well as what worked.

## Portfolio

Start with module projects and graduate to the eight [capstones](15_Capstone_Projects/README.md). Each portfolio project should include a problem statement, reproducible setup, architecture, tests, evaluation, limitations, and next steps.

## Track progress

1. Check topics in the module `PROGRESS.md`.
2. Update the root [PROGRESS.md](PROGRESS.md) weekly.
3. Update status and links in [PROJECTS.md](PROJECTS.md).
4. Log meaningful milestones in [CHANGELOG.md](CHANGELOG.md).

## First step

Open [01 Python](01_Python/README.md), read its syllabus, set up the environment, and complete the first practice session.
