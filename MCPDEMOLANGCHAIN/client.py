
import asyncio
import os

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

load_dotenv()

async def main():

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY missing in .env")

    client = MultiServerMCPClient({
        "math": {
            "command": r"C:\Users\KIIT0001\langgraph-chatbot\.venv\Scripts\python.exe",
            "args": [
                r"C:\Users\KIIT0001\langgraph-chatbot\MCPDEMOLANGCHAIN\mathserver.py"
            ],
            "transport": "stdio"
        },

        "weather": {
            "url": "http://127.0.0.1:8000/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    print("Available MCP tools:")
    for tool in tools:
        print(tool.name)

    model = ChatGroq(
        model="qwen/qwen3.8-27b",
        temperature=0
    )

    agent = create_react_agent(model, tools)

    response = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": "What is (3+5) x 12?"
            }
        ]
    })

    print("Agent Response:")
    print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
