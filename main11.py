from abc import ABC, abstractmethod

class Document(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def edit(self):
        pass

    @abstractmethod
    def save(self):
        pass


class WordDocument(Document):
    def open(self):
        return "Открыт Word документ"

    def edit(self):
        return "Редактируется Word документ"

    def save(self):
        return "Word документ сохранён"


class PdfDocument(Document):
    def open(self):
        return "Открыт PDF документ"

    def edit(self):
        return "Редактирование PDF документа ограничено"

    def save(self):
        return "PDF документ сохранён"


class SpreadsheetDocument(Document):
    def open(self):
        return "Открыта таблица"

    def edit(self):
        return "Редактируется таблица"

    def save(self):
        return "Таблица сохранена"


docs = [WordDocument(), PdfDocument(), SpreadsheetDocument()]

for doc in docs:
    print(doc.open())
    print(doc.edit())
    print(doc.save())
