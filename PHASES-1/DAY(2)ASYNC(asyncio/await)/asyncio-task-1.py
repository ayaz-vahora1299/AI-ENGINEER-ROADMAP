import asyncio

async def stream_answer(tokens):
   await asyncio.sleep(1)
   print(tokens,end=" ",flush=True)
   
        

async def log_usage():
    await asyncio.sleep(10)
    print("\n[System Log Tokens saved to DataBase]")

async def main():
    
     await asyncio.gather(
        stream_answer("Hello Good Morning AYAZ."),
        log_usage()
    )
    
asyncio.run(main())