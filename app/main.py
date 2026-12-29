import asyncio

import ingest
import logs
import search_agent


async def main():
    index = ingest.index_data("astral-sh", "uv")
    agent = search_agent.init_agent(index, "astral-sh", "uv")
    print("Ask a question about uv. Type 'stop' to exit.")

    while True:
        question = input("\nYour question: ").strip()
        if question.lower() == "stop":
            break
        if not question:
            continue
        try:
            result = await agent.run(question)
        except Exception as e:
            print("The request failed:", e)
            continue
        logs.record_interaction(question, result.output, result.new_messages())
        print("\n" + result.output)


if __name__ == "__main__":
    asyncio.run(main())
