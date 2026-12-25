# AI agent search

A LangChain **search agent** that answers questions using the web and returns a
**structured response** with its sources.

`main.py`:

- uses Google Gemini (`gemini-3.5-flash-lite`) as the LLM
- gives the agent one tool: `TavilySearch` (web search)
- builds the agent with `create_agent(...)` and a Pydantic `response_format`, so the
  answer follows this schema:

```python
class AgentResponse(BaseModel):
    answer: str
    sources: List[Source]   # Source = {url: str}
```

The example query is *"What is the weather in Tokyo"*.

## Setup

Requires Python 3.14 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a `.env` file in this folder:

```env
GOOGLE_API_KEY=your-gemini-key
TAVILY_API_KEY=your-tavily-key
```

## Run

```bash
uv run main.py
```

## Concepts covered

- `create_agent` from LangChain
- Giving an agent a tool (Tavily web search)
- Structured output with Pydantic models (`response_format`)
- Field descriptions to guide what the LLM puts in each field
