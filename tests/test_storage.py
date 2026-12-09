"""Тестове за JsonStorage (с временен файл - истинският workshop.json не се пипа)."""
import json
import os
import tempfile
import unittest

from models.child import Child
from models.gift import Toy, Book, Sweet
from models.storage import JsonStorage


class StorageTests(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "workshop.json")
        self.storage = JsonStorage(self.path)

    def tearDown(self):
        self.folder.cleanup()

    def test_missing_file_returns_two_empty_lists(self):
        self.assertEqual(self.storage.load(), ([], []))

    def test_empty_file_returns_two_empty_lists(self):
        open(self.path, "w").close()
        self.assertEqual(self.storage.load(), ([], []))

    def test_save_then_load_round_trip(self):
        gifts = [Toy(1, "Мече", 20, 3), Book(2, "Приказки", 15, 250), Sweet(3, "Шоколад", 2, 100)]
        child = Child(1, "Мария", 7, "София", behavior=4)
        child.add_wish(gifts[0])
        child.add_wish(gifts[2])
        self.storage.save([child], gifts)

        loaded_children, loaded_gifts = self.storage.load()
        self.assertEqual([g.to_dict() for g in loaded_gifts], [g.to_dict() for g in gifts])
        self.assertEqual(loaded_children[0].to_dict(), child.to_dict())
        # желанията са свързани с обектите от каталога
        self.assertEqual([w.name for w in loaded_children[0].wishes], ["Мече", "Шоколад"])

    def test_loaded_gifts_have_the_right_classes(self):
        self.storage.save([], [Toy(1, "Мече", 20, 3), Book(2, "Книга", 5, 100)])
        _, gifts = self.storage.load()
        self.assertEqual([g.category() for g in gifts], ["Играчка", "Книга"])

    def test_file_is_utf8_json_with_cyrillic(self):
        self.storage.save([], [Toy(1, "Мече", 20, 3)])
        with open(self.path, encoding="utf-8") as file:
            text = file.read()
        self.assertIn("Мече", text)                   # ensure_ascii=False
        self.assertEqual(json.loads(text)["gifts"][0]["type"], "Играчка")

    def test_no_temp_file_is_left_behind(self):
        self.storage.save([], [])
        self.assertEqual(os.listdir(self.folder.name), ["workshop.json"])

    def test_unknown_gift_type_raises(self):
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump({"gifts": [{"id": 1, "type": "Ракета", "name": "X", "price": 1}],
                       "children": []}, file)
        with self.assertRaises(ValueError):
            self.storage.load()

    def test_wish_that_is_no_longer_valid_is_skipped(self):
        """Ръчно редактиран файл: играчка за 10+ в писмото на 5-годишно дете."""
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump({
                "gifts": [{"id": 1, "type": "Играчка", "name": "Дрон", "price": 9, "min_age": 10},
                          {"id": 2, "type": "Книга", "name": "Книга", "price": 5, "pages": 50}],
                "children": [{"id": 1, "name": "Иван", "age": 5, "city": "Русе",
                              "behavior": 0, "wishes": [1, 2, 99]}]}, file)
        children, _ = self.storage.load()
        self.assertEqual([w.name for w in children[0].wishes], ["Книга"])


if __name__ == "__main__":
    unittest.main()
