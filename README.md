# AI Test Case Generator

A beginner-friendly FastAPI project that generates starter test cases from a software requirement. It includes a simple HTML frontend, basic styling, and CSV download support.

## What This Project Does

- Accepts a software requirement from the user
- Generates positive test cases
- Generates negative test cases
- Generates edge cases
- Generates security test cases
- Displays results in a clean UI
- Lets the user download the generated test cases as a CSV file

## Project Structure

```text
ai-testcase-generator/
├── app/
│   ├── __init__.py
│   └── main.py
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── .gitignore
├── README.md
└── requirements.txt
```

## What Each File Does

- `app/main.py`: FastAPI backend. It serves the page, generates test cases, and creates the CSV download.
- `app/__init__.py`: Marks the `app` folder as a Python package.
- `templates/index.html`: Simple HTML page with the input form and results layout.
- `static/style.css`: Basic professional styling for the frontend.
- `requirements.txt`: Python packages needed to run the project.
- `.gitignore`: Files and folders Git should ignore.
- `README.md`: Setup and usage instructions for GitHub.

## Step-by-Step Setup

### 1. Open the Project Folder

```bash
cd ai-testcase-generator
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI App

```bash
uvicorn app.main:app --reload
```

### 6. Open the App

Visit this URL in your browser:

```text
http://127.0.0.1:8000
```

## How To Use

1. Enter a software requirement, for example:

   ```text
   User should be able to reset their password using a registered email address.
   ```

2. Click **Generate test cases**.
3. Review the generated test cases.
4. Click **Download CSV** to save the results.

## Notes

This version uses a local rule-based generator, so it does not require an API key. You can later connect it to an LLM API if you want more advanced AI-generated output.

## GitHub Commands

If this folder is not already a Git repository, run:

```bash
git init
git add .
git commit -m "Initial AI test case generator"
```
