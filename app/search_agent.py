import os

from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from search_tools import SearchTool

SYSTEM_PROMPT = """
You answer questions about the {repo_owner}/{repo_name} documentation.
Search before answering, at most 2 times, using short keywords.
Answer only from the search results. If they don't contain the answer, say so.
Cite your sources as links:
[filename](https://github.com/{repo_owner}/{repo_name}/blob/main/filename)
""".strip()


def init_agent(index, repo_owner, repo_name):
    model = OpenAIChatModel(
        "openai/gpt-oss-20b",
        provider=OpenAIProvider(
            base_url="https://api.groq.com/openai/v1",
            api_key=os.environ["GROQ_API_KEY"],
        ),
    )
    return Agent(
        model,
        name="uv_docs_agent",
        instructions=SYSTEM_PROMPT.format(repo_owner=repo_owner, repo_name=repo_name),
        tools=[SearchTool(index).text_search],
        model_settings={"max_tokens": 1000},
    )
