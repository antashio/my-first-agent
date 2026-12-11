# My First Agent (From Scratch with Gemini)

A lightweight Agentic AI project built in Python without high-level agent frameworks, using the **Google GenAI SDK** (`google-genai`) and manual tool routing.

## Core Concept
$$\text{Agent} = \text{LLM} + \text{Tools} + \text{`while` loop}$$

- **Brain (Gemini):** Decides whether to answer directly or request tool calls (`calculate`, `get_weather`).
- **Hands (`tools.py` & `agent.py`):** Executes requested Python functions and returns JSON results back into the conversation loop.

## Project Structure
- `agent.py` — Main agent loop and interactive CLI prompt.
- `tools.py` — Tool definitions (`calculate` and `get_weather` using Open-Meteo).
- `test_gemini.py` — Minimal connectivity check for the Gemini API.
- `requirements.txt` — Python dependencies.

## Setup & Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your Gemini API key:**
   - **Windows (PowerShell):**
     ```powershell
     $env:GEMINI_API_KEY="YOUR_API_KEY"
     ```
   - **macOS / Linux:**
     ```bash
     export GEMINI_API_KEY="YOUR_API_KEY"
     ```

3. **Run the agent:**
   ```bash
   python agent.py
