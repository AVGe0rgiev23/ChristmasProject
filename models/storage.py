"""JsonStorage: единственото място, което знае как се пазят данните."""
import json
import os

from models.child import Child
from models.gift import Toy, Book, Sweet

# Регистър: текстът за вида в JSON -> класът на подаръка.
# Нов вид подарък се добавя САМО тук (и като клас в gift.py).
GIFT_TYPES = {"Играчка": Toy, "Книга": Book, "Сладкиш": Sweet}


class JsonStorage:
    """Записва и чете децата и подаръците от JSON файл."""

    def __init__(self, path):
        self.__path = path

    def save(self, children, gifts):
        data = {
            "gifts": [gift.to_dict() for gift in gifts],
            "children": [child.to_dict() for child in children],
        }
        folder = os.path.dirname(self.__path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        # Първо във временен файл, после замяна - така файлът не се чупи при срив.
        temp_path = self.__path + ".tmp"
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        os.replace(temp_path, self.__path)

    def load(self):
        """Връща (children, gifts). Ако файлът липсва или е празен - два празни списъка."""
        if not os.path.exists(self.__path):
            return [], []
        with open(self.__path, encoding="utf-8") as file:
            text = file.read()
        if not text.strip():
            return [], []

        data = json.loads(text)
        gifts = [self.__make_gift(item) for item in data.get("gifts", [])]
        gifts_by_id = {gift.id: gift for gift in gifts}
        children = [Child.from_dict(item, gifts_by_id) for item in data.get("children", [])]
        return children, gifts

    @staticmethod
    def __make_gift(item):
        gift_class = GIFT_TYPES.get(item.get("type"))
        if gift_class is None:
            raise ValueError(f"Непознат вид подарък във файла: {item.get('type')!r}")
        return gift_class.from_dict(item)
