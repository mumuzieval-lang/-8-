class Manager:
    def work(self):
        return "Управляет проектом"


class Developer:
    def work(self):
        return "Пишет код"


class Designer:
    def work(self):
        return "Создаёт дизайн"


employees = [Manager(), Developer(), Designer()]

for employee in employees:
    print(employee.work())
