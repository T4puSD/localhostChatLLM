from pydantic_settings import BaseSettings
import dotenv

dotenv.load_dotenv(override=True)


class Setings(BaseSettings):
    model_name: str = "lfm2.5-thinking:1.2b"


settings = Setings()
