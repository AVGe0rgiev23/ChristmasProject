"""Тестове на маршрутите с тестовия клиент на Flask (върху временно копие на данните)."""
import os
import shutil
import tempfile
import unittest

from app import create_app
from models import DATA_PATH, workshop
from models.storage import JsonStorage


class RouteTestCase(unittest.TestCase):
    """Всеки тест работи върху копие на demo данните - истинският файл не се пипа."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.copy_path = os.path.join(self.folder.name, "workshop.json")
        shutil.copy(DATA_PATH, self.copy_path)
        workshop.switch_storage(JsonStorage(self.copy_path))
        self.client = create_app().test_client()

    def tearDown(self):
        workshop.switch_storage(JsonStorage(DATA_PATH))
        self.folder.cleanup()

    def get_text(self, url, status=200):
        response = self.client.get(url, follow_redirects=True)
        self.assertEqual(response.status_code, status, url)
        return response.get_data(as_text=True)


class PageTests(RouteTestCase):

    def test_home_page_has_countdown_and_menu(self):
        text = self.get_text("/")
        self.assertIn("До Коледа", text)
        for link in ("/gifts/", "/children/"):
            self.assertIn(f'href="{link}"', text)

    def test_gifts_page_lists_all_gifts(self):
        text = self.get_text("/gifts")                     # пренасочва към /gifts/
        for name in ("Плюшено мече", "Приказки за лека нощ", "Медени курабии"):
            self.assertIn(name, text)

    def test_gifts_filter_by_category(self):
        text = self.get_text("/gifts?category=Книга")
        self.assertIn("Приказки за лека нощ", text)
        self.assertNotIn("Плюшено мече", text)

    def test_unknown_category_shows_empty_message_not_error(self):
        text = self.get_text("/gifts?category=Ракета")
        self.assertIn("Няма подаръци", text)

    def test_gifts_sorted_by_price(self):
        text = self.get_text("/gifts?sort=price")
        self.assertLess(text.index("Бонбони"), text.index("Плюшено мече"))   # 4.50 < 24.90
        self.assertLess(text.index("Плюшено мече"), text.index("Дрон"))      # 24.90 < 89.00

    def test_children_list(self):
        text = self.get_text("/children")
        self.assertIn("Мария", text)
        self.assertIn("лошо дете", text)                   # Георги

    def test_child_detail_shows_wishes(self):
        text = self.get_text("/children/1")
        self.assertIn("Мария", text)
        self.assertIn("добро дете", text)
        self.assertIn("Конструктор", text)

    def test_naughty_child_detail(self):
        self.assertIn("лошо дете", self.get_text("/children/3"))

    def test_missing_child_is_404(self):
        text = self.get_text("/children/999", status=404)
        self.assertIn("изгубила", text)                    # приятелската 404 страница

    def test_unknown_url_is_404(self):
        self.get_text("/nqma-takava-stranica", status=404)


if __name__ == "__main__":
    unittest.main()
