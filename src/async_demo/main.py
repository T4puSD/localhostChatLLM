from ollama import AsyncClient
import asyncio

import ollama
from aioconsole import aprint
from src.spinner.spinner import AsyncSpinner

async def main():
    try:
        messages = [{"role": "user", "content": "Why is the sky blue?"}]

        async with AsyncSpinner(interval_sec=0.2) as spinner:
            spinner.start()
            first_chunk = True
            async for part in await AsyncClient().chat(
                model="lfm2.5-thinking:1.2b", messages=messages, stream=True
            ):
                if first_chunk:
                    await spinner.stop()
                    first_chunk = False
                await aprint(part.message.content, end="", flush=True)
    except ollama.ResponseError as e:
        print("Error:", e.error)


if __name__ == "__main__":
    asyncio.run(main())
