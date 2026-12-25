# e-commerce agent

A shopping assistant agent built **three times**, each version removing one layer of
abstraction so you can see what LangChain does for you under the hood.

The agent has two tools:

| Tool | What it does |
|---|---|
| `get_product_price(product)` | Looks up a price in a small catalog (`laptop`, `headphones`, `keyboard`) |
| `apply_discount(price, discount_tier)` | Applies `bronze` (5%), `silver` (12%) or `gold` (23%) |

Every script answers the same question: *"What is the price of a laptop after applying a
gold discount?"* The system prompt forbids the model from guessing prices or doing the
math itself, so it has to call the tools in order.

## The three versions

### 1. `1_agent_loop_langchain_tool_calling.py` — LangChain tool calling

- Tools defined with the `@tool` decorator (schema generated from type hints + docstring)
- Model: Gemini (`google_genai:gemini-3.5-flash-lite`) via `init_chat_model`
- `llm.bind_tools(tools)` sends the tool schemas to the model
- Manual agent loop: call the LLM → run the first tool call → append a `ToolMessage` → repeat
  until there is no tool call (max 10 iterations)

### 2. `2_agent_loop_raw_function_calling.py` — Raw function calling with Ollama

- No LangChain: calls `ollama.chat(...)` directly
- Model: `qwen2.5:0.5b` running locally in Ollama
- Tool JSON schemas are **written by hand** (what `@tool` generated in version 1)
- LLM calls and tools are traced manually with LangSmith `@traceable`

### 3. `3_raw_react_prompt.py` — ReAct with a plain-text prompt

- No native tool calling at all: `ollama.chat` is called **without** `tools=`
- Tool descriptions are built from the function signatures/docstrings with `inspect`
  and pasted into a ReAct prompt (`Thought / Action / Action Input / Observation / Final Answer`)
- A stop token (`\nObservation`) stops the model so the real tool result can be injected
- `Action` and `Action Input` are parsed from the text with regex, and arguments are cast
  to the types in the function signature
- History is a single growing "scratchpad" string re-sent each iteration

## Setup

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

For versions 2 and 3, install [Ollama](https://ollama.com/) and pull the model:

```bash
ollama pull qwen2.5:0.5b
```

Create a `.env` file in this folder:

```env
GOOGLE_API_KEY=your-gemini-key        # version 1
LANGSMITH_TRACING=true                # optional: LangSmith tracing
LANGSMITH_API_KEY=your-langsmith-key  # optional
```

## Run

```bash
uv run 1_agent_loop_langchain_tool_calling.py
uv run 2_agent_loop_raw_function_calling.py
uv run 3_raw_react_prompt.py
```

## Concepts covered

- What an agent loop is (LLM → tool → observation → LLM …)
- What `@tool` and `bind_tools` hide: JSON tool schemas
- Native function calling vs. ReAct prompting
- Stop tokens, regex parsing, and why text-based tool calling is fragile
- Tracing agent runs with LangSmith
