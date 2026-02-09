from dataclasses import dataclass, field
from typing import Optional, List
from src.email_address import EmailAddress
from src.status import Status
from src.utils import clean_text

@dataclass
class Email:
    subject: str
    body: str
    sender: EmailAddress
    recipients: List[EmailAddress] | EmailAddress
    date: Optional[str] = None
    short_body: Optional[str] = None
    status: Status = Status.DRAFT

    def __post_init__(self):
        if isinstance(self.recipients, EmailAddress):
            self.recipients = [self.recipients]

    def get_recipients_str(self) -> str:
        if isinstance(self.recipients, list):
            return ', '.join(recipient.address for recipient in self.recipients)
        else:
            return self.recipients.address

    def clean_data(self) -> "Email":
        """
        Заменяет табы и переводы строк на пробелы для body и subject
        """
        self.body = clean_text(self.body)
        self.subject = clean_text(self.subject)
        return self

    def add_short_body(self, n=10) -> "Email":
        """
        Возвращает email с новым ключом email["short_body"] —
        по умолчанию первые 10 символов тела письма + "...".
        """

        if not self.body:
            return self

        if len(self.body) > n:
            self.short_body = self.body[:n] + '...'
        else:
            self.short_body = self.body

        return self

    def is_valid_fields(self) -> bool:
        """
         Возвращает True, если поля subject и body не пустые.
        """
        return bool(self.body) and bool(self.subject) and bool(self.sender) and bool(self.recipients)

    def prepare(self) -> "Email":
        """
        Подготавливает письмо для отправки (очистка subject/body и проверка, что subject/body не пустые).
        Если есть пустые поля — статус письма INVALID, иначе READY.
        """
        self.clean_data()
        if not self.is_valid_fields():
            self.status = Status.INVALID
        else:
            self.status = Status.READY
        return self

    def __repr__(self):
        return (f"Status: {self.status}\n"
               f"Кому: {self.get_recipients_str()}\n"
               f"От: {self.sender.masked}\n"
               f"Тема: {self.subject}, дата {self.date}\n"
               f"{self.body}")





