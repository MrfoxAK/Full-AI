"""Create the Full-AI learning workspace without overwriting existing files.

Run from anywhere with: python scripts/bootstrap_workspace.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

MODULES: dict[str, tuple[str, list[str]]] = {
    "01_Python": (
        "Python",
        [
            "Python fundamentals",
            "Variables and data types",
            "Operators",
            "Control flow",
            "Data structures",
            "Functions",
            "Object-oriented programming",
            "File handling",
            "Exception handling",
            "Modules and packages",
            "Decorators and generators",
            "Type hints",
            "Asynchronous programming",
            "Data structures and algorithms",
            "Testing and debugging",
        ],
    ),
    "02_Mathematics": (
        "Mathematics for AI",
        [
            "Linear algebra",
            "Calculus",
            "Probability",
            "Statistics",
            "Optimization",
            "Discrete mathematics",
            "Information theory",
        ],
    ),
    "03_SQL_and_Databases": (
        "SQL and Databases",
        [
            "SQL fundamentals",
            "Advanced SQL",
            "PostgreSQL",
            "SQLite",
            "NoSQL",
            "Redis",
            "Database design",
            "Vector databases",
        ],
    ),
    "04_Data_Science": (
        "Data Science",
        [
            "NumPy",
            "Pandas",
            "Matplotlib",
            "Seaborn",
            "Data cleaning",
            "Exploratory data analysis",
            "Data preprocessing",
            "Feature engineering",
            "Data visualization",
        ],
    ),
    "05_Machine_Learning": (
        "Machine Learning",
        [
            "Supervised learning",
            "Unsupervised learning",
            "Regression",
            "Classification",
            "Clustering",
            "Ensemble learning",
            "Dimensionality reduction",
            "Model evaluation",
            "Hyperparameter tuning",
            "Scikit-learn",
            "XGBoost",
            "Reinforcement learning fundamentals",
        ],
    ),
    "06_Deep_Learning": (
        "Deep Learning",
        [
            "Neural network fundamentals",
            "Activation functions",
            "Loss functions",
            "Backpropagation",
            "Optimization algorithms",
            "Artificial neural networks",
            "Convolutional neural networks",
            "Recurrent neural networks",
            "LSTM and GRU",
            "Autoencoders",
            "PyTorch",
            "TensorFlow fundamentals",
            "Model training and evaluation",
        ],
    ),
    "07_NLP": (
        "Natural Language Processing",
        [
            "Text preprocessing",
            "Tokenization",
            "Stemming and lemmatization",
            "Bag of words",
            "TF-IDF",
            "Word embeddings",
            "Sentiment analysis",
            "Text classification",
            "Named entity recognition",
            "Text summarization",
            "Semantic similarity",
        ],
    ),
    "08_Computer_Vision": (
        "Computer Vision",
        [
            "Image processing",
            "OpenCV",
            "Image classification",
            "Object detection",
            "Image segmentation",
            "Transfer learning",
            "Vision transformers",
            "OCR",
            "Video analysis",
        ],
    ),
    "09_Transformers_and_LLMs": (
        "Transformers and LLMs",
        [
            "Attention mechanism",
            "Self-attention",
            "Multi-head attention",
            "Transformer architecture",
            "Encoder-decoder architecture",
            "BERT architecture",
            "GPT-style architecture",
            "Tokenizers",
            "Hugging Face",
            "LLM training fundamentals",
            "Fine-tuning",
            "LoRA and QLoRA",
            "Quantization",
            "LLM inference",
        ],
    ),
    "10_Generative_AI": (
        "Generative AI",
        [
            "Generative AI fundamentals",
            "Prompt engineering",
            "Context engineering",
            "Structured outputs",
            "Function calling",
            "LLM APIs",
            "Open-source models",
            "Local LLMs",
            "Ollama",
            "Diffusion models",
            "Multimodal AI",
            "Image generation",
            "Audio and speech AI",
            "LLM evaluation",
            "AI safety and guardrails",
        ],
    ),
    "11_RAG": (
        "Retrieval-Augmented Generation",
        [
            "Embeddings",
            "Document loading",
            "Document chunking",
            "Vector databases",
            "Semantic search",
            "Hybrid search",
            "Reranking",
            "Retrieval pipelines",
            "Basic RAG",
            "Advanced RAG",
            "Graph RAG",
            "Multimodal RAG",
            "RAG evaluation",
        ],
    ),
    "12_Agentic_AI": (
        "Agentic AI",
        [
            "AI agent fundamentals",
            "Tool calling",
            "Agent memory",
            "Planning and reasoning",
            "Agent workflows",
            "LangChain",
            "LangGraph",
            "Multi-agent systems",
            "Model Context Protocol (MCP)",
            "Human-in-the-loop systems",
            "Agent evaluation",
            "Agent security",
            "Agent orchestration",
        ],
    ),
    "13_Full_Stack_AI": (
        "Full-Stack AI",
        [
            "HTML, CSS and JavaScript",
            "TypeScript",
            "React",
            "Next.js",
            "FastAPI",
            "REST APIs",
            "WebSockets",
            "Authentication and authorization",
            "Database integration",
            "AI model integration",
            "Streaming responses",
            "Full-stack AI application architecture",
            "AI SaaS development",
            "System design",
        ],
    ),
    "14_MLOps_and_Deployment": (
        "MLOps and Deployment",
        [
            "Linux fundamentals",
            "Shell scripting",
            "Docker",
            "Docker Compose",
            "Kubernetes fundamentals",
            "GitHub Actions",
            "CI/CD",
            "MLflow",
            "Experiment tracking",
            "Data and model versioning",
            "Model serving",
            "LLMOps",
            "Cloud computing",
            "Monitoring and logging",
            "Performance optimization",
            "Security and cost optimization",
        ],
    ),
    "16_Interview_Preparation": (
        "Interview Preparation",
        [
            "Python interview questions",
            "SQL interview questions",
            "Mathematics interview questions",
            "Machine learning interview questions",
            "Deep learning interview questions",
            "Generative AI interview questions",
            "LLM interview questions",
            "RAG interview questions",
            "Agentic AI interview questions",
            "MLOps interview questions",
            "AI system design",
            "Coding challenges",
            "Mock interviews",
            "Resume preparation",
            "Portfolio preparation",
        ],
    ),
}

CAPSTONES = [
    "End-to-End Machine Learning System",
    "Deep Learning Application",
    "AI Document Assistant",
    "Multimodal AI Assistant",
    "Agentic AI Research Assistant",
    "Multi-Agent Automation System",
    "Full-Stack AI SaaS Platform",
    "Production-Ready AI Platform",
]

TEMPLATES = [
    "python-project",
    "data-science-project",
    "machine-learning-project",
    "deep-learning-project",
    "generative-ai-project",
    "rag-application",
    "agentic-ai-application",
]


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def write(path: Path, content: str = "") -> bool:
    """Write a UTF-8 file only when it does not already exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return False
    path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return True


def keep(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    write(directory / ".gitkeep", "")


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def checklist(items: list[str]) -> str:
    return "\n".join(f"- [ ] {item}" for item in items)


def module_readme(name: str, title: str, topics: list[str]) -> str:
    prior = (
        "No prior module is required."
        if name == "01_Python"
        else "Complete the earlier roadmap modules that this subject builds on."
    )
    return f"""# {title}

## What this module covers

This module develops practical and conceptual skill in {title.lower()}, moving from fundamentals to applied work.

## Why it matters

These skills support reliable AI systems and provide the foundation for later production projects.

## Prerequisites

{prior}

## Learning objectives

{bullets([f"Explain and apply {topic.lower()}." for topic in topics])}

## Topic sequence

{chr(10).join(f"{i}. [{topic}](theory/{slug(topic)}/)" for i, topic in enumerate(topics, 1))}

## Learning cycle

Theory → Examples → Coding → Practice → Assignment → Mini Project → Major Project → Evaluation → Documentation → Revision

## Practical work

- Reproduce small examples without copy-paste.
- Complete the exercises in `practice/` and record decisions in `notes/`.
- Submit one assignment and one tested mini-project before advancing.

## Recommended projects

- Beginner: focused concept demonstrator.
- Intermediate: small end-to-end workflow with tests and documentation.
- Advanced: production-oriented system with evaluation and operational notes.

## Completion criteria

- [ ] Explain each syllabus topic in your own words.
- [ ] Complete at least 80% of practice tasks.
- [ ] Pass module tests and assignment rubric.
- [ ] Publish a documented project with reproducible setup.
- [ ] Complete revision notes and update `PROGRESS.md`.
"""


def create_modules() -> None:
    common = [
        "notes",
        "notebooks",
        "practice",
        "assignments",
        "resources",
        "tests",
        "datasets/raw",
        "datasets/processed",
        "projects/beginner",
        "projects/intermediate",
        "projects/advanced",
    ]
    for name, (title, topics) in MODULES.items():
        base = ROOT / name
        for folder in common:
            keep(base / folder)
        for topic in topics:
            keep(base / "theory" / slug(topic))
        write(base / "README.md", module_readme(name, title, topics))
        syllabus = "\n".join(
            f"## {i}. {topic}\n\n- Core concepts and vocabulary\n- Guided implementation or worked example\n- Practice task and reflection\n- Evidence: notes, code, test, or evaluation\n"
            for i, topic in enumerate(topics, 1)
        )
        write(
            base / "SYLLABUS.md",
            f"# {title} Syllabus\n\nFollow the sections in order; revisit prerequisites when an exercise exposes a gap.\n\n{syllabus}\n## Final assessment\n\nComplete one integrated project, explain tradeoffs, and document reproducibility and limitations.",
        )
        write(
            base / "CHEATSHEET.md",
            f"# {title} Cheatsheet\n\n> Add concise syntax, formulas, patterns, failure modes, and debugging tips as you learn.\n\n## Topics\n\n{bullets(topics)}\n\n## Common mistakes\n\n- [ ] Add mistakes discovered during practice.\n\n## Quick references\n\n- [ ] Add trusted primary documentation links.",
        )
        write(
            base / "PROGRESS.md",
            f"# {title} Progress\n\n## Topics\n\n{checklist(topics)}\n\n## Learning evidence\n\n- [ ] Theory notes\n- [ ] Practical exercises\n- [ ] Assignment\n- [ ] Beginner project\n- [ ] Intermediate project\n- [ ] Advanced project\n- [ ] Evaluation and revision",
        )
        write(
            base / "requirements.txt",
            "# Add only module-specific dependencies when needed.\n# Install the root development tools first: pip install -r ../requirements.txt",
        )


def create_root_docs() -> None:
    module_links = "\n".join(
        f"{i}. [{title}]({name}/README.md)"
        for i, (name, (title, _)) in enumerate(MODULES.items(), 1)
    )
    stack = "Python · Jupyter · SQL · NumPy · pandas · scikit-learn · PyTorch · Hugging Face · FastAPI · React/Next.js · Docker · GitHub Actions"
    write(
        ROOT / "README.md",
        f"""# Full-AI

A long-term, project-oriented learning workspace for progressing from programming fundamentals to production-grade full-stack AI engineering.

## Learning objectives

- Build sound foundations in Python, mathematics, data, and software engineering.
- Train, evaluate, deploy, and monitor ML, deep-learning, and generative-AI systems.
- Design RAG, agentic, multimodal, full-stack, and production AI applications.
- Produce an evidence-backed portfolio through progressively harder projects.

## Curriculum and navigation

{module_links}
16. [Capstone Projects](15_Capstone_Projects/README.md)

Supporting guides: [Roadmap](ROADMAP.md) · [Progress](PROGRESS.md) · [Project Catalog](PROJECTS.md) · [Glossary](GLOSSARY.md) · [Documentation](documentation/README.md)

## Repository structure

Numbered directories contain the curriculum. `templates/` holds reusable starters, `shared_utils/` holds tested cross-project helpers, `scripts/` automates safe maintenance, and `documentation/` records conventions and setup.

## Technology stack

{stack}

## Prerequisites

- Git, Python 3.11+, and VS Code
- A terminal and willingness to learn by building
- Node.js and Docker only when later modules require them

## Environment setup

```powershell
# Windows PowerShell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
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
""",
    )

    months = [
        (
            "Python and developer foundations",
            "Python fundamentals, Git, testing, debugging",
            "CLI learning tracker",
        ),
        (
            "Mathematics and SQL",
            "Linear algebra, probability, statistics, SQL design",
            "Analytics database",
        ),
        (
            "Data science",
            "NumPy, pandas, visualization, EDA, preprocessing",
            "Reproducible EDA report",
        ),
        (
            "Classical machine learning",
            "Supervised and unsupervised learning, evaluation",
            "End-to-end ML baseline",
        ),
        (
            "Deep learning",
            "Neural networks, PyTorch, CNNs, sequence models",
            "Deep-learning application",
        ),
        (
            "NLP and computer vision",
            "Text and image pipelines, transfer learning",
            "NLP or vision service",
        ),
        (
            "Transformers and LLMs",
            "Attention, architectures, fine-tuning, inference",
            "Transformer evaluation study",
        ),
        (
            "Generative AI",
            "Prompts, APIs, local models, multimodality, safety",
            "Structured-output AI app",
        ),
        ("RAG", "Ingestion, retrieval, reranking, evaluation", "AI document assistant"),
        ("Agentic AI", "Tools, memory, workflows, MCP, security", "Research agent"),
        (
            "Full-stack AI",
            "FastAPI, React/Next.js, streaming, auth, system design",
            "Full-stack AI SaaS MVP",
        ),
        (
            "MLOps and capstone",
            "Containers, CI/CD, serving, monitoring, portfolio",
            "Production-ready AI platform",
        ),
    ]
    roadmap_sections = []
    for i, (phase, focus, project) in enumerate(months, 1):
        roadmap_sections.append(f"""## Month {i}: {phase}

**Prerequisites:** completion evidence from the prior month (Month 1: Python installed and repository cloned).  
**Focus:** {focus}.  
**Recommended project:** {project}.

- Week 1: learn core concepts; create notes and small examples.
- Week 2: complete guided coding and deliberate practice.
- Week 3: finish an assignment and build the first project slice.
- Week 4: test, evaluate, document, revise, and demonstrate the result.

**Expected outcome:** explain the core ideas and apply them in a reproducible artifact.  
**Completion criteria:** ≥80% topic checklist, assignment reviewed, project tests pass, README and evaluation complete.
""")
    write(
        ROOT / "ROADMAP.md",
        "# 12-Month Full-AI Roadmap\n\nUse this as a paced default, not a deadline. Spend extra time on foundations when needed. Every month ends with evidence: code, tests, evaluation, and reflection.\n\n"
        + "\n".join(roadmap_sections)
        + "\n## Graduation criteria\n\n- Complete all foundational modules and at least four advanced modules.\n- Deliver three polished capstones, including one production deployment design.\n- Demonstrate testing, evaluation, security, monitoring, and cost awareness.\n- Complete mock interviews and a portfolio walkthrough.",
    )

    progress_sections = []
    for name, (title, topics) in MODULES.items():
        progress_sections.append(
            f"## [{title}]({name}/PROGRESS.md)\n\n{checklist(topics)}\n\n- [ ] Assignment\n- [ ] Mini-project\n- [ ] Major project\n- [ ] Evaluation and revision"
        )
    write(
        ROOT / "PROGRESS.md",
        "# Full-AI Progress Tracker\n\nUpdate weekly. A checked item should link to or name evidence in your notes, code, tests, or project documentation.\n\n"
        + "\n\n".join(progress_sections)
        + "\n\n## Portfolio and interviews\n\n- [ ] Three portfolio-ready major projects\n- [ ] One production-oriented capstone\n- [ ] Resume and portfolio review\n- [ ] Four mock interviews\n- [ ] Final revision plan",
    )

    rows = []
    skills = [
        "Python, testing, APIs",
        "PyTorch, evaluation",
        "RAG, embeddings, FastAPI",
        "Vision, audio, LLMs",
        "Agents, tools, RAG",
        "Multi-agent orchestration",
        "Full-stack, auth, LLM APIs",
        "MLOps, observability, security",
    ]
    tech = [
        "Python, scikit-learn, FastAPI",
        "PyTorch, MLflow",
        "FastAPI, vector DB, evaluation",
        "PyTorch, multimodal APIs",
        "LangGraph, tools, RAG",
        "Agent framework, queues",
        "Next.js, FastAPI, PostgreSQL",
        "Docker, CI/CD, monitoring",
    ]
    for i, title in enumerate(CAPSTONES, 1):
        directory = f"15_Capstone_Projects/{i:02d}_{slug(title)}"
        difficulty = "Intermediate" if i <= 2 else "Advanced"
        rows.append(
            f"| [{title}]({directory}/README.md) | {difficulty} | {skills[i - 1]} | Build and evaluate an end-to-end system | {tech[i - 1]} | Code, tests, evaluation, docs, demo | Not started |"
        )
    write(
        ROOT / "PROJECTS.md",
        "# Project Catalog\n\nStatuses: Not started · In progress · Blocked · Complete. Add module mini-projects beneath this table as you begin them.\n\n| Project | Difficulty | Required skills | Objective | Stack | Deliverables | Status |\n|---|---|---|---|---|---|---|\n"
        + "\n".join(rows),
    )

    glossary = {
        "AI and ML": [
            "Artificial intelligence (AI)",
            "Feature",
            "Label",
            "Model",
            "Training",
            "Inference",
            "Generalization",
            "Overfitting",
            "Baseline",
        ],
        "Deep Learning": [
            "Tensor",
            "Gradient",
            "Backpropagation",
            "Activation function",
            "Loss function",
            "Epoch",
            "Batch",
            "Embedding",
        ],
        "LLMs and Generative AI": [
            "Token",
            "Context window",
            "Temperature",
            "Hallucination",
            "Prompt",
            "Fine-tuning",
            "LoRA",
            "Quantization",
        ],
        "RAG": [
            "Chunking",
            "Retriever",
            "Vector database",
            "Semantic search",
            "Hybrid search",
            "Reranker",
            "Groundedness",
        ],
        "Agentic AI": [
            "Agent",
            "Tool calling",
            "Memory",
            "Planning",
            "Human in the loop",
            "MCP",
            "Orchestration",
        ],
        "MLOps": [
            "Experiment tracking",
            "Data drift",
            "Model registry",
            "CI/CD",
            "Model serving",
            "Observability",
            "Rollback",
            "SLA/SLO",
        ],
    }
    entries = []
    for section, terms in glossary.items():
        entries.append(
            f"## {section}\n\n"
            + "\n".join(
                f"### {term}\n\n**Definition:** _Add a precise explanation._  \n**Example:** _Add an applied example._  \n**Related:** _Link related terms._"
                for term in terms
            )
        )
    write(
        ROOT / "GLOSSARY.md",
        "# Full-AI Glossary\n\nMaintain definitions in your own words and cite a primary source when precision matters.\n\n"
        + "\n\n".join(entries),
    )
    write(
        ROOT / "CHANGELOG.md",
        "# Changelog\n\nAll notable learning-workspace changes are recorded here.\n\n## [Unreleased]\n\n### Added\n\n- Initial curriculum, project templates, automation, documentation, and development configuration.",
    )


def create_capstones() -> None:
    base = ROOT / "15_Capstone_Projects"
    links = []
    for i, title in enumerate(CAPSTONES, 1):
        project = base / f"{i:02d}_{slug(title)}"
        for folder in [
            "src",
            "tests",
            "docs",
            "evaluation",
            "configs",
            "data/raw",
            "data/processed",
        ]:
            keep(project / folder)
        write(
            project / "README.md",
            f"""# {title}

## Goal

Design and implement a portfolio-quality {title.lower()} with reproducible setup, explicit evaluation, and production tradeoffs.

## Required deliverables

- [ ] Problem statement, users, scope, and non-goals
- [ ] Architecture and data flow
- [ ] Tested implementation and safe configuration
- [ ] Evaluation dataset, metrics, baseline, and error analysis
- [ ] Security, privacy, cost, and operational notes
- [ ] Demo, limitations, and next steps

## Milestones

1. Define acceptance criteria and baseline.
2. Build the smallest end-to-end vertical slice.
3. Evaluate, diagnose, and improve it.
4. Add testing, observability, and deployment design.
5. Document decisions and present the result.
""",
        )
        links.append(f"{i}. [{title}]({project.name}/README.md)")
    write(
        base / "README.md",
        "# Capstone Projects\n\nThese projects integrate multiple modules. Start only after the listed prerequisites in the project catalog are comfortable.\n\n"
        + "\n".join(links)
        + "\n\n## Quality bar\n\nA capstone is complete when another learner can reproduce it, its evaluation supports its claims, and its limitations and operational risks are explicit.",
    )
    write(base / "PROGRESS.md", "# Capstone Progress\n\n" + checklist(CAPSTONES))


def create_templates() -> None:
    for template in TEMPLATES:
        base = ROOT / "templates" / template
        for folder in ["src", "tests", "docs", "configs", "data/raw", "data/processed"]:
            keep(base / folder)
        write(
            base / "README.md",
            f"# {template.replace('-', ' ').title()} Template\n\nCopy this directory with `python scripts/scaffold_project.py {template} <destination>`. Replace placeholders, document setup, add tests, and keep generated data and secrets out of Git.\n\n## Suggested workflow\n\n1. Define the problem and acceptance criteria.\n2. Create a small tested vertical slice.\n3. Add evaluation and error analysis.\n4. Document limitations and operational concerns.",
        )
        write(
            base / "pyproject.toml",
            '[project]\nname = "replace-me"\nversion = "0.1.0"\nrequires-python = ">=3.11"\ndependencies = []\n\n[tool.pytest.ini_options]\ntestpaths = ["tests"]',
        )
        write(base / "requirements.txt", "# Add only dependencies required by this project.")
        write(
            base / ".env.example",
            "# Copy to .env and add local values. Never commit .env.\nAPP_ENV=development",
        )
        write(
            base / ".gitignore",
            ".env\n.venv/\n__pycache__/\n.pytest_cache/\ndata/raw/*\n!data/raw/.gitkeep",
        )

    base = ROOT / "templates" / "full-stack-ai-application"
    folders = [
        "frontend",
        "backend/api",
        "backend/services",
        "backend/schemas",
        "ai_engine/models",
        "ai_engine/training",
        "ai_engine/inference",
        "ai_engine/prompts",
        "ai_engine/embeddings",
        "ai_engine/rag",
        "ai_engine/agents",
        "data/raw",
        "data/processed",
        "database",
        "notebooks",
        "evaluation",
        "tests",
        "monitoring",
        "configs",
        "deployment",
        "docs",
    ]
    for folder in folders:
        keep(base / folder)
    for package in [
        "backend",
        "backend/api",
        "backend/services",
        "backend/schemas",
        "ai_engine",
        "ai_engine/inference",
        "ai_engine/rag",
        "ai_engine/agents",
    ]:
        write(base / package / "__init__.py", "")
    write(
        base / "backend/main.py",
        '"""Minimal application entry point; add routes as features are implemented."""\n\nfrom fastapi import FastAPI\n\napp = FastAPI(title="AI Application")\n\n\n@app.get("/health")\ndef health() -> dict[str, str]:\n    return {"status": "ok"}',
    )
    write(
        base / "README.md",
        "# Full-Stack AI Application Template\n\nA clean separation between web UI, API orchestration, AI capabilities, data, evaluation, and operations. Start with one end-to-end use case and add complexity only when evidence requires it.\n\n## Run the starter API\n\n```bash\npip install -r requirements.txt\nuvicorn backend.main:app --reload\n```\n\nThe starter exposes `GET /health`. Add authentication, persistence, AI providers, and evaluation deliberately; never commit secrets.",
    )
    write(base / "requirements.txt", "fastapi>=0.115,<1.0\nuvicorn[standard]>=0.30,<1.0")
    write(
        base / "pyproject.toml",
        '[project]\nname = "ai-application"\nversion = "0.1.0"\nrequires-python = ">=3.11"\ndependencies = ["fastapi>=0.115,<1.0", "uvicorn[standard]>=0.30,<1.0"]\n\n[tool.pytest.ini_options]\ntestpaths = ["tests"]',
    )
    write(base / ".env.example", "APP_ENV=development\n# AI_API_KEY=replace-locally")
    write(
        base / ".gitignore",
        ".env\n.venv/\nnode_modules/\n__pycache__/\n.pytest_cache/\ndata/raw/*\n!data/raw/.gitkeep",
    )
    write(
        base / "Dockerfile",
        'FROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nCMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]',
    )


def create_configuration() -> None:
    write(
        ROOT / ".gitignore",
        """# Secrets and local configuration
.env
.env.*
!.env.example
*.pem
*.key

# Python
.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/
dist/
build/
*.egg-info/

# Jupyter and editors
.ipynb_checkpoints/
.idea/
*.code-workspace

# Data, models, and experiments
**/datasets/raw/*
!**/datasets/raw/.gitkeep
**/data/raw/*
!**/data/raw/.gitkeep
*.parquet
*.h5
*.onnx
*.pt
*.pth
*.ckpt
*.safetensors
checkpoints/
models/
runs/
outputs/
mlruns/
wandb/

# JavaScript, logs, and OS files
node_modules/
*.log
logs/
.DS_Store
Thumbs.db
tmp/
temp/
""",
    )
    write(
        ROOT / ".env.example",
        "# Copy to .env. Add secrets only to the untracked .env file.\nAPP_ENV=development\nLOG_LEVEL=INFO\n# OPENAI_API_KEY=replace-locally",
    )
    write(
        ROOT / ".editorconfig",
        "root = true\n\n[*]\ncharset = utf-8\nend_of_line = lf\ninsert_final_newline = true\ntrim_trailing_whitespace = true\nindent_style = space\nindent_size = 4\n\n[*.{json,yml,yaml,md}]\nindent_size = 2\n\n[*.md]\ntrim_trailing_whitespace = false",
    )
    write(
        ROOT / "requirements.txt",
        "# Shared development tools only; install domain libraries per module.\njupyterlab>=4.2,<5\npytest>=8.2,<9\nruff>=0.8,<1\nmypy>=1.11,<2\npre-commit>=3.8,<5",
    )
    write(
        ROOT / "pyproject.toml",
        """[project]
name = "full-ai-learning-workspace"
version = "0.1.0"
description = "Tooling for the Full-AI learning workspace"
requires-python = ">=3.11"

[tool.ruff]
line-length = 100
target-version = "py311"
extend-exclude = ["templates"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM"]
ignore = ["E501"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"

[tool.pytest.ini_options]
testpaths = ["tests", "shared_utils/tests"]
addopts = "-ra"
pythonpath = ["."]

[tool.mypy]
python_version = "3.11"
strict = true
warn_unused_configs = true
exclude = "templates/"
""",
    )
    write(
        ROOT / ".vscode/settings.json",
        json.dumps(
            {
                "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe",
                "python.testing.pytestEnabled": True,
                "python.testing.pytestArgs": ["tests", "shared_utils/tests"],
                "python.analysis.typeCheckingMode": "basic",
                "[python]": {
                    "editor.defaultFormatter": "charliermarsh.ruff",
                    "editor.formatOnSave": True,
                    "editor.codeActionsOnSave": {
                        "source.fixAll.ruff": "explicit",
                        "source.organizeImports.ruff": "explicit",
                    },
                },
                "[json]": {"editor.defaultFormatter": "esbenp.prettier-vscode"},
                "[markdown]": {"editor.wordWrap": "on"},
                "files.encoding": "utf8",
                "files.eol": "\n",
                "jupyter.askForKernelRestart": False,
            },
            indent=2,
        ),
    )
    write(
        ROOT / ".vscode/extensions.json",
        json.dumps(
            {
                "recommendations": [
                    "ms-python.python",
                    "ms-python.vscode-pylance",
                    "ms-toolsai.jupyter",
                    "charliermarsh.ruff",
                    "ms-python.mypy-type-checker",
                    "eamodio.gitlens",
                    "esbenp.prettier-vscode",
                    "redhat.vscode-yaml",
                    "yzhang.markdown-all-in-one",
                ]
            },
            indent=2,
        ),
    )
    write(
        ROOT / ".vscode/launch.json",
        json.dumps(
            {
                "version": "0.2.0",
                "configurations": [
                    {
                        "name": "Python: Current File",
                        "type": "debugpy",
                        "request": "launch",
                        "program": "${file}",
                        "console": "integratedTerminal",
                        "justMyCode": True,
                    }
                ],
            },
            indent=2,
        ),
    )
    write(
        ROOT / ".github/workflows/quality.yml",
        """name: quality

on:
  push:
  pull_request:

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: pip
      - run: python -m pip install --upgrade pip
      - run: pip install -r requirements.txt
      - run: ruff check .
      - run: ruff format --check .
      - run: mypy shared_utils scripts
      - run: pytest
      - run: python scripts/validate_structure.py
""",
    )


def create_utilities_and_docs() -> None:
    write(
        ROOT / "shared_utils/__init__.py",
        '"""Small, tested utilities shared by learning projects."""',
    )
    write(
        ROOT / "shared_utils/paths.py",
        '"""Portable workspace path helpers."""\n\nfrom pathlib import Path\n\n\ndef repository_root() -> Path:\n    """Return the Full-AI repository root."""\n    return Path(__file__).resolve().parents[1]',
    )
    write(
        ROOT / "shared_utils/tests/test_paths.py",
        'from shared_utils.paths import repository_root\n\n\ndef test_repository_root_contains_readme() -> None:\n    assert (repository_root() / "README.md").is_file()',
    )
    write(
        ROOT / "documentation/README.md",
        "# Documentation\n\n- [Learning conventions](learning-conventions.md)\n- [Project quality checklist](project-quality-checklist.md)\n- [Environment and dependency policy](environment-policy.md)\n- [Contributing](CONTRIBUTING.md)",
    )
    write(
        ROOT / "documentation/learning-conventions.md",
        "# Learning Conventions\n\nUse `snake_case` for Python files and folders, clear notebook names such as `01_exploration.ipynb`, and small commits. Keep raw data immutable, put derived data in `processed/`, and record sources and licenses. Every project documents its question, assumptions, metrics, results, limitations, and next step.",
    )
    write(
        ROOT / "documentation/project-quality-checklist.md",
        "# Project Quality Checklist\n\n- [ ] Problem, user, scope, non-goals, and acceptance criteria are explicit.\n- [ ] Setup is reproducible and secrets are excluded.\n- [ ] Code is modular, typed where valuable, linted, and tested.\n- [ ] Evaluation includes a baseline, metrics, error analysis, and limitations.\n- [ ] Data provenance, privacy, safety, security, cost, and licenses are considered.\n- [ ] Architecture, operations, monitoring, and rollback are documented.\n- [ ] README includes setup, usage, results, and next steps.",
    )
    write(
        ROOT / "documentation/environment-policy.md",
        "# Environment and Dependency Policy\n\nUse one root virtual environment for shared development tools and a project or module environment when dependencies conflict. Pin compatible ranges, document Python versions, and avoid GPU builds until a project requires them. Never install packages system-wide. Do not download datasets or model weights during initial setup.",
    )
    write(
        ROOT / "documentation/CONTRIBUTING.md",
        "# Contributing\n\nCreate a branch, make a focused change, run `ruff check .`, `ruff format --check .`, `mypy shared_utils scripts`, `pytest`, and `python scripts/validate_structure.py`, then update documentation or the changelog when behavior changes. Do not commit secrets, raw datasets, model weights, generated outputs, or licensed material without permission.",
    )
    write(
        ROOT / "resources/README.md",
        "# Shared Resources\n\nStore curated links, reading lists, dataset metadata, and reusable references here. Prefer primary documentation and papers. Record title, source, license, date accessed, and why the resource is useful. Do not commit large or restricted files.",
    )


def create_automation() -> None:
    write(
        ROOT / "scripts/validate_structure.py",
        '''"""Validate required workspace paths and local Markdown links."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["README.md", "ROADMAP.md", "PROGRESS.md", "PROJECTS.md", "GLOSSARY.md", "CHANGELOG.md", "pyproject.toml", ".github/workflows/quality.yml"] + [f"{i:02d}_{name}" for i, name in enumerate(["Python", "Mathematics", "SQL_and_Databases", "Data_Science", "Machine_Learning", "Deep_Learning", "NLP", "Computer_Vision", "Transformers_and_LLMs", "Generative_AI", "RAG", "Agentic_AI", "Full_Stack_AI", "MLOps_and_Deployment", "Capstone_Projects", "Interview_Preparation"], 1)]

def main() -> int:
    errors = [f"Missing: {item}" for item in REQUIRED if not (ROOT / item).exists()]
    pattern = re.compile(r"(?<!!)\\[[^]]*]\\(([^)]+)\\)")
    for doc in ROOT.rglob("*.md"):
        text = doc.read_text(encoding="utf-8")
        for raw in pattern.findall(text):
            target = raw.split("#", 1)[0].strip().strip("<>")
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (doc.parent / target).resolve().exists():
                errors.append(f"Broken link: {doc.relative_to(ROOT)} -> {raw}")
    if errors:
        print("\\n".join(errors))
        return 1
    print("Structure and local Markdown links are valid.")
    return 0

if __name__ == "__main__":
    sys.exit(main())''',
    )
    write(
        ROOT / "scripts/scaffold_project.py",
        '''"""Copy a reusable template without overwriting an existing destination."""
from __future__ import annotations
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("template", help="Directory name under templates/")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = ROOT / "templates" / args.template
    destination = args.destination.resolve()
    if not source.is_dir():
        raise SystemExit(f"Unknown template: {args.template}")
    if destination.exists():
        raise SystemExit(f"Destination already exists: {destination}")
    shutil.copytree(source, destination)
    print(f"Created {destination}")

if __name__ == "__main__":
    main()''',
    )
    write(
        ROOT / "scripts/create_learning_project.py",
        '''"""Create a safe learning-project skeleton inside a module."""
from __future__ import annotations
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("module", help="Example: 01_Python")
    parser.add_argument("level", choices=["beginner", "intermediate", "advanced"])
    parser.add_argument("name")
    args = parser.parse_args()
    module = (ROOT / args.module).resolve()
    if module.parent != ROOT or not module.is_dir():
        raise SystemExit("Module must be an existing direct child of the repository root.")
    destination = module / "projects" / args.level / slug(args.name)
    if destination.exists():
        raise SystemExit(f"Project already exists: {destination}")
    for folder in [destination / "src", destination / "tests", destination / "docs"]:
        folder.mkdir(parents=True)
        (folder / ".gitkeep").touch()
    (destination / "README.md").write_text(f"# {args.name}\\n\\n## Objective\\n\\nDefine the problem and acceptance criteria.\\n\\n## Deliverables\\n\\n- [ ] Implementation\\n- [ ] Tests\\n- [ ] Evaluation\\n- [ ] Documentation\\n", encoding="utf-8")
    print(f"Created {destination}")

if __name__ == "__main__":
    main()''',
    )
    write(
        ROOT / "scripts/check_progress.py",
        '''"""Summarize checked and unchecked Markdown tasks."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
files = [ROOT / "PROGRESS.md", *ROOT.glob("[0-9][0-9]_*/PROGRESS.md")]
checked = total = 0
for path in files:
    text = path.read_text(encoding="utf-8")
    states = re.findall(r"^- \\[([ xX])\\] ", text, flags=re.MULTILINE)
    total += len(states)
    checked += sum(state.lower() == "x" for state in states)
percent = (checked / total * 100) if total else 0
print(f"Progress: {checked}/{total} tasks complete ({percent:.1f}%)")''',
    )
    write(
        ROOT / "scripts/show_tree.py",
        '''"""Display a portable repository tree while skipping generated directories."""
from __future__ import annotations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "node_modules", "__pycache__"}

def walk(path: Path, prefix: str = "") -> None:
    entries = sorted((p for p in path.iterdir() if p.name not in SKIP), key=lambda p: (p.is_file(), p.name.lower()))
    for index, entry in enumerate(entries):
        last = index == len(entries) - 1
        print(f"{prefix}{'└── ' if last else '├── '}{entry.name}{'/' if entry.is_dir() else ''}")
        if entry.is_dir():
            walk(entry, prefix + ("    " if last else "│   "))

print(f"{ROOT.name}/")
walk(ROOT)''',
    )
    write(
        ROOT / "scripts/README.md",
        "# Automation Scripts\n\nAll scripts are local, lightweight, and avoid overwriting existing work.\n\n- `bootstrap_workspace.py`: creates any missing foundational workspace content.\n- `validate_structure.py`: checks required paths and local Markdown links.\n- `create_learning_project.py MODULE LEVEL NAME`: creates a module project skeleton.\n- `scaffold_project.py TEMPLATE DESTINATION`: copies a reusable template to a new destination.\n- `check_progress.py`: summarizes Markdown checklist completion.\n- `show_tree.py`: prints the repository tree.\n\nRun scripts from the repository root with `python scripts/<name>.py`.",
    )


def main() -> None:
    create_modules()
    create_root_docs()
    create_capstones()
    create_templates()
    create_configuration()
    create_utilities_and_docs()
    create_automation()
    print(f"Full-AI workspace is ready at {ROOT}")


if __name__ == "__main__":
    main()
