from ollama import AsyncClient
import asyncio

import ollama

from spinner.spinner import AsyncSpinner

# MODEL_NAME = "gemma4:e2b"
MODEL_NAME = "lfm2.5-thinking:1.2b"


async def main():
    try:
        messages = [{"role": "user", "content": "Why is the sky blue?"}]

        async with AsyncSpinner(interval_sec=0.2) as spinner:
            spinner.start()
            first_chunk = True
            async for part in await AsyncClient().chat(
                model=MODEL_NAME, messages=messages, stream=True
            ):
                if first_chunk:
                    await spinner.stop()
                    first_chunk = False
                print(part.message.content, end="", flush=True)
    except ollama.ResponseError as e:
        print("Error:", e.error)


if __name__ == "__main__":
    asyncio.run(main())
