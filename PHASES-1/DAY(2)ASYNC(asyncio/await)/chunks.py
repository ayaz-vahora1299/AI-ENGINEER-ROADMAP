import asyncio

# Simulates an LLM sending response chunks one by one
async def llm_stream(prompt):
    print(f"User: {prompt}\nAI: ", end="")
    chunks = ["Async ", "makes ", "LLM ", "streaming ", "fast ", "and ", "smooth!"]
    
    for chunk in chunks:
        await asyncio.sleep(0.2)          # Wait for next token without freezing
        print(chunk, end="", flush=True)  # Print word immediately on same line
    print()

async def main():
    await llm_stream("Why use async in AI?")

asyncio.run(main())
