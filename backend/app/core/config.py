from dotenv import load_dotenv
from pydantic_settings import BaseSettings


load_dotenv()


class Config(BaseSettings):
    app_name: str = "TennisQServer"
    debug: bool = False
    db_host: str = ""
    db_port: str = ""
    db_name: str = ""
    db_user: str = ""
    db_pass: str = ""

    db_test_name: str = ""
    db_test_host: str = ""
    db_test_port: str = ""
    db_test_name: str = ""
    db_test_user: str = ""
    db_test_pass: str = ""

    @property
    def db_url(self):
        return f"postgresql+psycopg://{self.db_user}:{self.db_pass}@{self.db_host}:{self.db_port}/{self.db_name}"

    @property
    def test_db_url(self):
        return f"postgresql+psycopg://{self.db_test_user}:{self.db_test_pass}@{self.db_test_host}:{self.db_test_port}/{self.db_test_name}"


config = Config()
