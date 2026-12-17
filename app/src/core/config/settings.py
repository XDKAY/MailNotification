from dotenv import find_dotenv
from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = (
    "settings",
)

class MailRuSettings(BaseModel):
    host: str
    email: SecretStr
    password: SecretStr


class BotSettings(BaseModel):
    token: SecretStr
    chat_id: SecretStr

    @property
    def url(self) -> str:
        return f"https://api.telegram.org/bot{self.token.get_secret_value()}/sendMessage"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=find_dotenv(),
        env_file_encoding="utf-8",
        env_prefix="app_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    mail: MailRuSettings
    bot: BotSettings


settings = Settings()
