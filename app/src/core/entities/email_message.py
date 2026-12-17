from mailpeek.message import Message

from app.src.core.utils.datetime import get_current_datetime

__all__ = (
    "MessageMetaData",
)


class MessageMetaData:
    def __init__(self, message: Message) -> None:
        self._message = message

    def __str__(self) -> str:
        attachments = self.attachments()

        return (
            f"📨 Новое письмо\n\n"
            f"Дата: {get_current_datetime()}\n"
            f"От: {self.addresses()}\n"
            f"Тема: {self.subject()}\n"
            f"Вложения: {', '.join(attachments) if attachments else ''}"
        )

    def addresses(self) -> str:
        data = self._message.get_addresses("from")

        if not data:
            return "Неизвестна"

        return data[0][1]

    def subject(self) -> str:
        data = self._message.get_subject()

        if not data:
            return "Без темы"

        return data

    def attachments(self) -> list[str]:
        return [
            part.sanitized_filename or part.filename
            for part in self._message.mailparts
            if (part.filename or part.sanitized_filename)
        ]
