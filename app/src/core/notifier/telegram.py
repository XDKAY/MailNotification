from httpx import AsyncClient

from app.src.core.config.settings import settings
from app.src.core.entities.email_message import MessageMetaData

__all__ = (
    "telegram_notifier",
)


class TelegramNotifier:
    def __init__(self) -> None:
        self._client: AsyncClient | None = None
        self._url = settings.bot.url
        self._chat_id = settings.bot.chat_id.get_secret_value()

    async def _get_client(self) -> AsyncClient:
        if self._client is None:
            self._client = AsyncClient(timeout=10.0)

        return self._client

    async def send_notification(self, message: MessageMetaData) -> None:

        client = await self._get_client()
        await client.post(
            self._url,
            json={"chat_id": self._chat_id, "text": str(message)},
        )


telegram_notifier = TelegramNotifier()
