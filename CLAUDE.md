# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Python 3.13+, managed with Poetry. Run everything from the repository root: both the `src.ai_chatbot...` imports and the CSV path depend on the working directory.

```sh
poetry install
poetry run poe llm    # start the interactive chatbot (python -m src.ai_chatbot.main)
```

Type `quit` or press Ctrl+C to exit; both ask for confirmation.

No tests, linter or formatter are configured.

## Configuration

Copy `.env.example` to `.env`. `core/config.py` reads these with `os.getenv` and does not validate them, so a missing value only surfaces where it is used:

- `API_KEY`, `API_BASE_URL`, `LLM_NAME`: any OpenAI-compatible endpoint, called through the `openai` client.
- `EMPLOYEE_DATA_FILE_ADDRESS`: CSV path relative to `src/ai_chatbot/uploads`, with a leading separator (`"\\employee_data\\employees.csv"`).

## Architecture

A single-process command-line SQL assistant. It does not execute SQL or connect to a database; the CSV is only prompt context.

1. Importing `main.py` loads the CSV at module level, so a bad path or missing variable fails before `main()` runs.
2. `read_csv` returns a `(headers, rows)` tuple, which is formatted as is into the `{CSV_DATA}` placeholder of a `PromptTemplate` member to make the system prompt. The entire CSV is therefore sent to the model with every request.
3. The loop appends each user and assistant message to the in-memory `chat_logs` and resends the full history each turn. Nothing is persisted or trimmed.

`PromptTemplate` has zero-, one- and few-shot variants; `main()` hardcodes `FEW_SHOT_PROMPT`. Templates go through `str.format`, so literal braces in them must be escaped as `{{ }}`.

## Known pitfalls

- `get_file_path` in `utils/util.py` joins paths with hardcoded backslashes, so the app only starts on Windows. On Linux and macOS it raises `FileNotFoundError`. A fix must also handle the backslashes in `EMPLOYEE_DATA_FILE_ADDRESS`.
- The chat loop catches every `Exception` and prints only `Some occured.`, hiding API errors. If the model call fails, the user message also stays in `chat_logs`.
- There is no `.gitignore`, and `__pycache__` files are tracked. A new `.env` will show up as untracked, so do not stage it.
