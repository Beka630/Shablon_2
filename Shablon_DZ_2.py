# =========================================
# DRY, KISS, YAGNI principles — Python
# =========================================

# ---------- DRY ----------
def log(message: str, level: str = "INFO"):
    print(f"{level}: {message}")


# Ортақ конфигурация
CONFIG = {
    "connection_string": "Server=myServer;Database=myDb;User Id=myUser;Password=myPass;"
}


class DatabaseService:
    def connect(self):
        connection = CONFIG["connection_string"]
        log("Connected to database", "INFO")


class LoggingService:
    def log_to_db(self, message: str):
        connection = CONFIG["connection_string"]
        log(f"Log saved: {message}", "INFO")


# ---------- KISS ----------
def process_numbers(numbers):
    if not numbers:
        return

    for number in numbers:
        if number > 0:
            print(number)


def print_positive_numbers(numbers):
    for number in numbers:
        if number > 0:
            print(number)


def divide(a, b):
    if b == 0:
        return 0
    return a / b


# ---------- YAGNI ----------
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email


class UserRepository:
    def save(self, user: User):
        log(f"User {user.name} saved", "INFO")


class EmailService:
    def send(self, user: User):
        log(f"Email sent to {user.email}", "INFO")


class FileReader:
    def read_file(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()


class ReportGenerator:
    def generate_pdf(self):
        log("PDF report generated", "INFO")


# ---------- TEST ----------
if __name__ == "__main__":
    log("Program started")

    db = DatabaseService()
    db.connect()

    process_numbers([1, -2, 3, 0, 5])
    print(divide(10, 2))

    user = User("Alice", "alice@mail.com")
    UserRepository().save(user)
    EmailService().send(user)

    ReportGenerator().generate_pdf()
