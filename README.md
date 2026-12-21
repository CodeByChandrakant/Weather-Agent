# Weather Agent 🌦️

A Python AI agent that uses Groq LLM tool calling to fetch real-time weather information.

## Features

- Understands natural-language weather queries.
- Uses LLM tool calling to decide when to fetch weather.
- Fetches weather information through an external weather API.
- Responds conversationally.

## Tech Stack

- Python
- Groq API
- LLM Function Calling
- Requests
- JSON

## Project Structure

```text
Weather-Agent/
├── weather_agent.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/CodeByChandrakant/Weather-Agent.git
cd Weather-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the agent

```bash
python weather_agent.py
```

## Author

[CodeByChandrakant](https://github.com/CodeByChandrakant)