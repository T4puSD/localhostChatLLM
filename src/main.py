from typing import Iterator
from ollama import ListResponse, ProgressResponse, chat
import ollama

from spinner.spinner import Spinner

# MODEL_NAME = "gemma4:e2b"
MODEL_NAME = "lfm2.5-thinking:1.2b"


def main():
    with Spinner(interval_sec=0.2) as spinner:
        try:
            ensure_model_available(model_name=MODEL_NAME)
            stream = chat(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": "Why is the sky blue?"}],
                stream=True,
            )

            spinner.start()
            for chunk in stream:
                spinner.stop()
                print(chunk.message.content, end="", flush=True)
        except ollama.ResponseError as e:
            print("Error: ", e.error)


def ensure_model_available(model_name: str):
    if is_model_locally_available(model_name):
        print(f"Model: {model_name} is available in localhost")

    else:
        with Spinner(interval_sec=0.2) as spinner:
            try:
                print(
                    f"Model: {model_name} not available in local, pulling in from remote"
                )
                progres_stream: Iterator[ProgressResponse] = ollama.pull(
                    model_name, stream=True
                )

                print(f"Downloading Model: {model_name}")

                spinner.start()
                for progres in progres_stream:
                    if progres.completed:
                        spinner.stop()
            except Exception as e:
                print(f"Error occured while downloading: {model_name}")
                print("Error: ", e)


def is_model_locally_available(model_name: str):
    available_models: ListResponse = ollama.list()

    for available_model in available_models.models:
        if model_name == available_model.model:
            return True

    return False


if __name__ == "__main__":
    main()
