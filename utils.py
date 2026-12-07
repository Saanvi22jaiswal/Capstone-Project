from datetime import datetime


def log(message):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_message = f"{timestamp} : {message}\n"

    with open("logs/security.log", "a") as file:
        file.write(log_message)
