from copy import deepcopy
from datetime import datetime
from src.email import Email
from src.email_address import EmailAddress
from src.status import Status


class EmailService:
    def __init__(self, email: Email):
        self.email = email

    def add_send_date(self) -> str:
        send_date = datetime.now().strftime("%Y-%m-%d")
        return send_date

    def send_email(self):
        emails = []
        for recipient in self.email.recipients:
            email_copy = deepcopy(self.email)
            email_copy.date = self.add_send_date()
            email_copy.recipients = [recipient]

            if email_copy.status == Status.READY:
                email_copy.status = Status.SENT
            else:
                email_copy.status = Status.FAILED
            emails.append(email_copy)
        return emails


email2 = Email(
    subject="Newsletter",
    body= 'some text 84865 4854 854 4 lt,nlk   kflhkmn',
    sender= EmailAddress("user1@ex.com"),
    recipients=[
        EmailAddress("user1@ex.com"),
        EmailAddress("user2@ex.com"),
        EmailAddress("user3@ex.com")
    ],
    date=None,
    short_body= None,
    status=Status.DRAFT
)
a = EmailService(email2)
print(a.add_send_date())


