import asyncio
from collections.abc import Awaitable, Callable
from typing import Optional

from mailpeek.imap_idle_listener import IMAPIdleListener
from mailpeek.message import Message

from app.src.core.config.settings import settings
from app.src.core.entities.email_message import MessageMetaData
from app.src.core.notifier.telegram import telegram_notifier

__all__ = (
    "imap_listener",
)


class ImapListener(IMAPIdleListener):
    def __init__(
        self,
        host: str,
        email: str,
        password: str,
        callback_function: Callable[[MessageMetaData], Awaitable[None]],
    ) -> None:
        self._listener = IMAPIdleListener(
            host=host,
            email=email,
            password=password,
            idle_timeout=60,
            callback=self._on_email
        )

        self._collback_function = callback_function
        self._loop: Optional[asyncio.AbstractEventLoop] = None

    async def start_listen(self) -> None:
        self._loop = asyncio.get_running_loop()
        await asyncio.to_thread(self._listener.start)

    async def stop_listen(self) -> None:
        await asyncio.to_thread(self._listener.stop)

    async def _send_email_message(self, message: Message) -> None:
        await self._collback_function(MessageMetaData(message))

    def _on_email(self, message: Message) -> None:
        if self._loop:
            future = asyncio.run_coroutine_threadsafe(
                self._send_email_message(message),
                self._loop
            )

            def callback(future):
                try:
                    future.result()
                except Exception:
                    import logging
                    logging.exception("Error processing email")

            future.add_done_callback(callback)


imap_listener = ImapListener(
    host=settings.mail.host,
    email=settings.mail.email.get_secret_value(),
    password=settings.mail.password.get_secret_value(),
    callback_function=telegram_notifier.send_notification
)
