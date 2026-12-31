# OpenAI API in Python

A beginner-friendly command-line chatbot using the official OpenAI Python SDK.

## Features
- Connects to an OpenAI model using the Python SDK.
- Keeps the API key in an environment variable (never hard-code it).
- Interactive chatbot with an `exit` command.
- Optional temperature comparison script.

## Requirements
- Python 3.9+
- An OpenAI API key with API billing enabled.

## 1. Set up the project

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**
```cmd
.venv\Scripts\activate.bat
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 2. Configure your API key

Copy `.env.example` to `.env` and add your key:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
```

Get an API key from https://platform.openai.com/api-keys

**Important:** Never commit `.env` or share your API key. The `.gitignore` file excludes it.

## 3. Run the chatbot

```bash
python chatbot.py
```

Type a message and press Enter. Type `exit` to quit.

## 4. Compare temperatures

```bash
python temperature_test.py
```

This sends the same prompt at three temperature settings. API usage may incur charges.

## Project files

```text
openai-api-python-project/
├── chatbot.py
├── temperature_test.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Troubleshooting
- **Missing API key:** Check that `.env` exists in the project folder and contains `OPENAI_API_KEY=...`.
- **Authentication error:** Create/check your API key in the OpenAI Platform.
- **Insufficient quota or billing error:** Check API billing and usage limits in the OpenAI Platform.
- **Model access error:** Set `OPENAI_MODEL` in `.env` to a model available to your API project.

## Security
If a key is accidentally pushed to GitHub, revoke it immediately and create a new one. Removing it in a later commit does not make the exposed key safe.
https://roadmap.sh/projects/openai-api-python
