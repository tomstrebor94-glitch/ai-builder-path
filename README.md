# AI Builder Path

Self-paced daily projects that take you from a Python-for-AI toolkit to shipping AI agents. Built in Cursor or VS Code — both work on a Mac — and tracked in this repo.

Work at your own pace. There are no week numbers and no deadlines — move faster or slower depending on your free time. Finish a day when you can explain the code, then start the next one.

## Phases

### Phase 1 — Python for AI toolkit

Not a set of standalone lessons. You already know basic Python, so these are picked up inside the projects as you go:

- Virtual environments (`venv`)
- Secrets in `.env` (never commit the real file)
- `requests` and JSON
- pandas
- Typing and Pydantic basics

### Phase 2 — LLM fundamentals

Tokens, context windows, temperature, prompting patterns, structured JSON output, and the cost of each call. Day 1 is a transaction categoriser powered by an LLM. A CLI chatbot comes later in this phase.

### Phase 3 — APIs and tool use

The OpenAI and Anthropic SDKs, streaming, function calling, and wrapping your scripts in a small FastAPI service or a Streamlit app.

### Phase 4 — RAG

Embeddings, chunking, vector stores (Chroma, pgvector), retrieval quality, and citations. You'll build Q&A over your own documents, such as fund factsheets or regulatory PDFs.

### Phase 5 — Agents

The agent loop, tools, memory, planning, MCP servers, and when not to use an agent at all. You'll build a research agent and your own MCP tool.

### Phase 6 — Evaluation

Test sets, scoring the model with another LLM (LLM-as-judge), regression checks, and tracing. Every earlier project gets its own evals.

### Phase 7 — Context engineering and shipping

Context design, caching, guardrails, cost and latency tuning, and deployment. It ends with a capstone fintech AI tool you can show in interviews.

## How I learn

- I write the core prompt and the core logic myself first.
- AI may write boilerplate and some logic, but I must be able to explain every line.
- Every day ends with three "explain-it-back" questions.
- Once a week I do a no-AI rebuild of a small piece.

## Repo convention

Each day lives in its own folder:

```
day-NN-short-name/
  README.md    # what I built, what I learned, what confused me
  ...code
```

Progress is tracked in [PROGRESS.md](PROGRESS.md).

## What's kept out of git

Bank CSVs, API keys, and virtual environments are gitignored so they never get committed.

- `*.csv` — real transaction exports stay on your machine. Put a Monzo export in the day's folder locally; git will ignore it.
- `*.example.csv` is the exception. Sample files with clearly fake data (like Day 1's `sample_transactions.example.csv`) *are* committed so you can practise without real bank data.
- `.env` — API keys and other secrets. Copy `.env.example` to `.env` and fill it in; `.env.example` is committed, `.env` is not.
- `.venv/` — your local virtual environment.
