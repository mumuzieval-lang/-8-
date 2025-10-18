class EmailNotification:
    def send(self, message):
        return f"Отправлено Email: {message}"


class SMSNotification:
    def send(self, message):
        return f"Отправлено SMS: {message}"


class PushNotification:
    def send(self, message):
        return f"Отправлено Push-уведомление: {message}"


notifications = [EmailNotification(), SMSNotification(), PushNotification()]

for notifier in notifications:
    print(notifier.send("Привет!"))
