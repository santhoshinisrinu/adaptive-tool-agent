# Adaptive Tool Agent

An AI-powered adaptive tool execution agent that intelligently selects and executes suitable tools based on user requests.

## Project Overview

The Adaptive Tool Agent is a Python-based application that combines Large Language Models (LLMs), rule-based decision-making and conversation memory to process user requests and execute appropriate tools.

It uses Groq API for intelligent tool selection and automatically switches to rule-based selection when the LLM is unavailable.

## Features

- **Adaptive Tool Selection:** Selects appropriate tools based on user input.
- **LLM Integration:** Uses Groq API for intelligent tool selection.
- **Rule-Based Fallback:** Continues working when the LLM is unavailable.
- **Conversation Memory:** Maintains recent conversation context.
- **Contextual Understanding:** Supports follow-up requests using previous interactions.
- **Tool Chaining:** Supports sequential execution of tools.
- **REST API:** Provides endpoints through FastAPI.
- **API Documentation:** Interactive Swagger UI.

## Available Tools

| Tool | Description |
|---|---|
| Calculator | Performs mathematical calculations |
| Text Analyzer | Counts words, characters and sentences |
| Greeting | Responds to greetings |
| Uppercase | Converts text into uppercase |
| Email Validator | Validates email addresses |

## Technologies Used

- Python
- FastAPI
- Groq API
- Large Language Models (LLM)
- NLP concepts
- Regular Expressions
- Pydantic
- Uvicorn
- Python-dotenv

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/health` | Health check |
| POST | `/chat` | Process user requests |
| GET | `/tools` | Display available tools |
| GET | `/history` | Retrieve conversation history |
| DELETE | `/history` | Clear conversation history |

## Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd adaptive-tool-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install fastapi uvicorn pydantic python-dotenv requests groq
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Add:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=qwen/qwen3.8-27b
```

Never upload your actual API key to GitHub.

### 6. Start the application

```bash
uvicorn app.main:app --reload
```

### 7. Open API documentation

Visit:

`http://127.0.0.1:8000/docs`

## Testing

Run the agent test suite:

```bash
python -m tests.test_agent
```

The test suite covers:

- Mathematical calculations
- Text analysis
- Greeting responses
- Uppercase conversion
- Email validation
- Invalid email handling
- Contextual conversation memory
- Sequential tool execution

## Project Objective

The objective of this project is to develop an adaptive AI agent capable of understanding user requests, selecting suitable tools and executing tasks efficiently through intelligent tool selection and fallback mechanisms.

## Conclusion

The Adaptive Tool Agent demonstrates how LLM integration, rule-based decision-making, conversation memory and multiple utility tools can be combined into a unified AI-powered application.