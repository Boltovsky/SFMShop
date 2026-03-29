from models.exceptions import ValidationError


class User:

    def __init__(self, name, email):
        self.name = name
        self.set_email(email)
    
    def set_email(self, email):
        if '@' not in email:
            raise ValidationError("Неверный формат email")
        self._email = email

    def get_email(self):
        return self._email
    
    def get_info(self):
        return f"Пользователь:{self.name}, Email: {self.email}"
    
    def validate_email(self,email):
        parts = email.split('@')
        if len(parts) != 2:
            raise ValidationError("Неверный формат email: должен содержать один символ @")
        
        local_part, domain = parts
        
        if not local_part:
            raise ValidationError("Неверный формат email: отсутствует локальная часть")
        if not domain:
            raise ValidationError("Неверный формат email: отсутствует доменная часть")
        if '.' not in domain:
            raise ValidationError("Неверный формат email: домен должен содержать точку")
        return True