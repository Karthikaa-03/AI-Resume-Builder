# AI Resume Builder

A beginner-friendly Python web application that helps users prepare a resume with AI-assisted writing. The app collects resume details, creates a prompt for ChatGPT or Gemini, accepts reviewed AI-generated text, previews the resume, and downloads it as a PDF.

## Features

- Personal information form
- Education, skills, projects, experience, and achievements sections
- Copyable AI writing prompt for ChatGPT or Gemini
- Fields to paste an AI-generated professional summary and project descriptions
- Resume preview
- Downloadable A4 PDF

## Technology stack

- Python
- Streamlit
- ReportLab
- ChatGPT or Google Gemini (used separately for writing assistance)

> This version does not call an AI API directly. It creates a prompt that you can use with an AI assistant, then lets you paste the reviewed result into the app. This avoids storing an API key in the project.

## Project structure

```text
AI-Resume-Builder/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.9 or newer
- Visual Studio Code (recommended)
- Internet connection to install the Python packages and use an external AI assistant

## Setup on Windows

1. Download or clone this repository.
2. Open the `AI-Resume-Builder` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

5. Activate it in PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell activation is blocked, use Command Prompt:

   ```cmd
   .venv\Scripts\activate.bat
   ```

6. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python -m streamlit run app.py
   ```

8. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## How to use

1. Enter your name and target job role.
2. Add education, skills, projects, and any genuine experience.
3. Click **Save details and create AI prompt**.
4. Copy the generated prompt into ChatGPT or Gemini.
5. Ask the AI assistant to follow the prompt and generate the requested sections.
6. Review the response for accuracy. Do not include invented qualifications or experience.
7. Paste the summary and improved project descriptions into the app.
8. Review the resume preview.
9. Click **Download resume as PDF**.

## Testing checklist

- [ ] App starts without errors.
- [ ] Empty name or target role shows a validation message.
- [ ] Valid details create an AI prompt.
- [ ] Resume preview displays entered information.
- [ ] PDF download works and opens correctly.
- [ ] Downloaded PDF contains the expected sections.

## Privacy and responsible use

- Use sample information while testing.
- Do not enter passwords, government identity numbers, or other sensitive information.
- Review all AI-generated text before using it.
- Never claim skills, qualifications, work experience, or achievements that you do not have.
- Do not commit private files, API keys, or personal resume PDFs to a public repository.

## Future improvements

- Direct integration with an AI API using secure environment variables
- Multiple resume templates
- Editable work experience entries
- More PDF styling options
- DOCX export

## Project information

- **Project:** AI Resume Builder
- **Level:** Beginner
- **Category:** AI-assisted Python mini project
