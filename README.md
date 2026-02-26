# First AI Agent

A starter **AI agent project** built in Python. It includes:

- A reusable `FirstAIAgent` class.
- Built-in tools for:
  - greeting/help responses,
  - safe arithmetic calculation,
  - current local time lookup.
- Optional OpenAI fallback if you provide an API key.
- A command-line chat loop.
- Unit tests.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m first_ai_agent.cli
```

Then type prompts like:

- `hello`
- `calculate 12 * (5 + 2)`
- `what time is it?`

Type `exit` to quit.

## Project structure

```text
src/first_ai_agent/
  agent.py      # agent logic + tools
  cli.py        # terminal chat app
tests/
  test_agent.py # unit tests
```

## Optional OpenAI fallback

If the agent cannot match a local tool, it can call OpenAI (optional):

1. Install dependencies from `requirements.txt`.
2. Set an API key:
   ```bash
   export OPENAI_API_KEY="your-key"
   ```
3. Ask any non-tool prompt.

Without an API key, the agent returns a helpful local fallback message.

## Run tests

```bash
python -m unittest discover -s tests
```
