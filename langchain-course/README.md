# langchain-course

A first LangChain example: a **prompt template piped into an LLM** (LCEL chain).

`main.py` takes a block of biographical text, fills it into a `PromptTemplate`, and asks
the model for:

1. a short summary
2. two interesting facts about the person

```python
chain = summary_prompt_template | llm
response = chain.invoke(input={"information": information})
```

## Model

- Default: Google Gemini (`gemini-3.5-flash-lite`) via `langchain-google-genai`.
- Alternative (commented out): a local/cloud model through Ollama via `langchain-ollama`.

## Setup

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a `.env` file in this folder:

```env
GOOGLE_API_KEY=your-gemini-key
```

## Run

```bash
uv run main.py
```

## Concepts covered

- `PromptTemplate` with input variables
- Chaining a prompt and a model with the `|` operator
- Swapping LLM providers (Gemini ↔ Ollama)
