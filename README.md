# Weather-Agent
A Python AI agent that provides weather information.
# Weather AI Agent 🌦️

A Python-based AI agent that uses LLM tool calling to fetch real-time weather information for a given city.

## Features
- Understands natural language queries.
- Uses LLM tool calling to decide when to fetch weather.
- Retrieves weather information using the weather API.
- Returns weather results through conversational responses.

## Tech Stack
- Python
- Groq API
- LLM Function Calling
- Weather API
- Requests
- JSON

## Setup

1. Clone the repository:
   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate into the project:
   ```bash
   cd weather-agent
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your Groq API key:
   ```env
   api_key=YOUR_GROQ_API_KEY
   ```

5. Run the agent:
   ```bash
   python main.py
   ```

## Example

**User:** What's the weather in Delhi?

**Agent:** Fetches weather information and responds with the result.

## Author
CodeByChandrakant
