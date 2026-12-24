import asyncio
import time

# Ek fake AI API call jo 2 second leti hai
async def ask_ai(model_name, prompt):
    print(f"[{model_name}] Soch raha hai...")
    await asyncio.sleep(2)  # 2 second ka non-blocking wait (time.sleep nahi!)
    return f"[{model_name}] Answer ready for: '{prompt}'"

async def main():
    start = time.time()

    # Dono AI models ko EK SAATH (parallel) chalaya
    results = await asyncio.gather(
        ask_ai("GPT-4", "What is Async?"),
        ask_ai("Gemini", "What is AI?")
    )

    for res in results:
        print(res)

    print(f"Total time laga: {round(time.time() - start, 2)} seconds")

# Program run karo
asyncio.run(main())
