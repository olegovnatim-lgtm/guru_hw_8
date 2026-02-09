


class EmailAddress:

    def __init__(self, address):
        address = self.normalize_addresses(address)
        if self.check_correct_email(address):
            self._address = address
        else:
            raise ValueError("Email address is not valid")

    @property
    def address(self):
        return self._address

    @property
    def masked(self) -> str:
        masked_email = self._address[:2] + "***@" + self._address[self._address.find("@") + 1:]
        return masked_email


    def check_correct_email(self, email) -> bool:
        """
        Проверка корректности email: cодержит @ и оканчивается на .com/.ru/.net
        """
        correct_domains = ('.com', '.ru', '.net')
        return '@' in email and email.endswith(correct_domains)

    def normalize_addresses(self, value: str) -> str:
        """
        Возвращает значение, в котором адрес приведен к нижнему регистру и очищен от пробелов по краям.
        """
        return value.lower().strip()


