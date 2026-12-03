# agent_utils.py
import os

_agent = None


def _get_agent():
    from pydantic_ai.agent import Agent
    from pydantic_ai.common_tools.tavily import tavily_search_tool

    global _agent
    groq_api_key = os.getenv("GROQ_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")

    if not groq_api_key:
        raise ValueError("GROQ_API_KEY is not configured.")
    if not tavily_api_key:
        raise ValueError("TAVILY_API_KEY is not configured.")

    if _agent is None:
        _agent = Agent(
            "groq:openai/gpt-oss-20b",
            tools=[tavily_search_tool(tavily_api_key)],
            system_prompt="Search Tavily for the given query and return the results.",
        )
    return _agent

def get_search_results(query: str) -> str:
    agent = _get_agent()
    result = agent.run_sync(query)
    return result.output
