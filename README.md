🏆 AI-Powered Team Optimizer
📋 Overview

AI-Powered Team Optimizer is an intelligent decision-support system that uses advanced machine learning to analyze team composition, collaboration patterns, and performance data to recommend optimal team structures.
It helps organizations maximize productivity, reduce risks, and improve collaboration by making data-driven team decisions.

🎯 Key Features
🔍 Team Composition Analysis

Skill Gap Detection – Identifies missing or weak competencies

Personality Balance – Ensures complementary personality traits for synergy
# Task Optimizer (Streamlit)

Small Streamlit app for task management and mood/visual sentiment analysis.

This repository is the local copy of the Task Optimizer Streamlit project used in debugging and development.

## Quickstart (Windows)

Prerequisites
- Python 3.8+ (3.10–3.12 recommended)
- Git

Recommended workflow (PowerShell):

```powershell
cd C:\path\to\Task_optimizer_new
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run the app:

```powershell
cd C:\Users\admin\Downloads\Task_o\Task_optimizer_new
& "C:\Users\admin\Downloads\Task_o\.venv\Scripts\python.exe" -m streamlit run app.py
```

Default local URL: http://localhost:8501

## Visual analysis notes
- Visual sentiment uses DeepFace / OpenCV / retinaface and requires large ML packages (tensorflow-cpu or tensorflow).
- If visual analysis is disabled in the UI, check server logs for import errors (missing packages) and ensure the process was restarted after installing packages.
- Camera input (`st.camera_input`) requires the browser and OS to allow camera access for `http://localhost:8501`.

If you want visual features working locally, install the heavy deps into the same venv used to run Streamlit:

```powershell
pip install deepface opencv-python-headless tensorflow-cpu mtcnn tf-keras
```

Note: TensorFlow wheels are large and may take time to download.

## Project structure
- `app.py` — Streamlit entrypoint and UI
- `utils/` — sentiment analysis, visual analysis, fusion engine, visualizations
- `database/` — simple SQLite models and operations

## How I packaged and pushed (this session)
- Updated README with these instructions
- Attempted to add/commit/push the repository to the provided remote

## Contributing
- Open an issue or submit a PR with enhancements or fixes.

## License
MIT
