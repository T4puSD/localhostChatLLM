import aioconsole
from ollama import AsyncClient
import asyncio

import ollama
from aioconsole import aprint
from src.spinner.spinner import AsyncSpinner


async def generate(messages: list[dict[str, str]]) -> str:
    response = ""

    try:
        async with AsyncSpinner(interval_sec=0.2) as spinner:
            spinner.start()
            first_chunk = True
            async for part in await AsyncClient().chat(
                model="lfm2.5-thinking:1.2b", messages=messages, stream=True
            ):
                if part.message.content and first_chunk:
                    await spinner.stop()
                    first_chunk = False
                if part.message.content:
                    response += part.message.content
                    chunk = part.message.content
                    if len(chunk) >= 2 and chunk[-1] in ".!?" and chunk[-2] != " ":
                        await aprint(chunk, end=" ", flush=True)
                    else:
                        await aprint(chunk, end="", flush=True)

        return response
    except ollama.ResponseError as e:
        print("Error:", e.error)
        return f"Error occured during response generation: {e.error}"


async def main():
    messagse = []

    await aprint("Hostlm - Your local LLM")
    await aprint("=" * 20)

    query = ""
    while query != "q":
        query = await aioconsole.ainput(
            "\nType your query (press q and enter to exit): "
        )
        if query == "q":
            await aprint("Existing system")
            continue
        if query == "d":
            await aprint(messagse)
            break

        messagse.append({"role": "user", "content": query})
        response = await generate(messagse)
        messagse.append({"role": "assistant", "content": response})


def _main():
    asyncio.run(main())


if __name__ == "__main__":
    _main()
