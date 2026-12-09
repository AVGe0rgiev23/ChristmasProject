"""Тестове на маршрутите с тестовия клиент на Flask (върху временно копие на данните)."""
import os
import shutil
import tempfile
import unittest

from app import create_app
from models import DATA_PATH, workshop
from models.storage import JsonStorage
from models.workshop import Workshop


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

    def post_text(self, url, data=None, status=200):
        """POST и проследяване на пренасочването - връща крайната страница."""
        response = self.client.post(url, data=data or {}, follow_redirects=True)
        self.assertEqual(response.status_code, status, url)
        return response.get_data(as_text=True)

    def saved(self):
        """Какво е записано във файла - нов Workshop над същото копие (като рестарт)."""
        return Workshop(JsonStorage(self.copy_path))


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


class NewGiftFormTests(RouteTestCase):

    def test_form_offers_every_kind_with_its_own_fields(self):
        text = self.get_text("/gifts/new")
        for kind in ("Играчка", "Книга", "Сладкиш"):
            self.assertIn(kind, text)
        for label in ("Минимална възраст", "Брой страници", "Тегло"):
            self.assertIn(label, text)

    def test_add_toy_saves_and_redirects_with_success_message(self):
        text = self.post_text("/gifts/new", {"type": "Играчка", "name": "Влакче", "price": "12.5",
                                             "min_age": "4"})
        self.assertIn("flash-success", text)
        self.assertIn("Влакче", text)                      # вече е в каталога
        self.assertEqual(self.saved().gifts[-1].name, "Влакче")

    def test_add_book_and_sweet(self):
        self.post_text("/gifts/new",
                       {"type": "Книга", "name": "Роман", "price": "10", "pages": "320"})
        self.post_text("/gifts/new",
                       {"type": "Сладкиш", "name": "Локум", "price": "3", "weight_g": "90"})
        categories = [g.category() for g in self.saved().gifts][-2:]
        self.assertEqual(categories, ["Книга", "Сладкиш"])

    def test_invalid_data_shows_error_keeps_values_and_saves_nothing(self):
        cases = [
            {"type": "Играчка", "name": "Влакче", "price": "-5", "min_age": "4"},     # цена < 0
            {"type": "Играчка", "name": "Влакче", "price": "abc", "min_age": "4"},    # не е число
            {"type": "Играчка", "name": "", "price": "5", "min_age": "4"},            # празно име
            {"type": "Играчка", "name": "Влакче", "price": "5", "min_age": "40"},     # възраст
            {"type": "Играчка", "name": "Влакче", "price": "5"},                      # липсва поле
            {"type": "Книга", "name": "Роман", "price": "5", "pages": "0"},           # 0 страници
            {"type": "Ракета", "name": "Х", "price": "5"},                            # непознат вид
            {"name": "Х", "price": "5"},                                              # без вид
        ]
        for data in cases:
            with self.subTest(data=data):
                text = self.post_text("/gifts/new", data)
                self.assertIn("flash-error", text)
                self.assertNotIn("flash-success", text)
        self.assertEqual(len(self.saved().gifts), 9)  # както в demo данните

    def test_error_form_keeps_what_the_user_typed(self):
        text = self.post_text("/gifts/new", {"type": "Книга", "name": "Роман", "price": "-1",
                                             "pages": "320"})
        self.assertIn('value="Роман"', text)
        self.assertIn('value="320"', text)


class NewChildFormTests(RouteTestCase):

    def test_form_renders(self):
        self.assertIn("Възраст", self.get_text("/children/new"))

    def test_add_child_saves_and_shows_in_list(self):
        text = self.post_text("/children/new", {"name": "Дани", "age": "6", "city": "Русе"})
        self.assertIn("flash-success", text)
        self.assertIn("Дани", text)
        self.assertEqual(self.saved().children[-1].city, "Русе")

    def test_invalid_child_shows_error_and_saves_nothing(self):
        cases = [
            {"name": "", "age": "6", "city": "Русе"},          # празно име
            {"name": "Дани", "age": "0", "city": "Русе"},      # под 1
            {"name": "Дани", "age": "15", "city": "Русе"},     # над 14
            {"name": "Дани", "age": "abc", "city": "Русе"},    # не е число
            {"name": "Дани", "age": "", "city": "Русе"},       # празна възраст
            {"name": "Дани", "age": "6", "city": "  "},        # празен град
            {"age": "6", "city": "Русе"},                      # липсва полето за име
        ]
        for data in cases:
            with self.subTest(data=data):
                text = self.post_text("/children/new", data)
                self.assertIn("flash-error", text)
        self.assertEqual(len(self.saved().children), 6)

    def test_age_error_message_is_shown(self):
        text = self.post_text("/children/new", {"name": "Дани", "age": "99", "city": "Русе"})
        self.assertIn("между 1 и 14", text)


class DeedTests(RouteTestCase):

    def test_good_deed_adds_a_point(self):
        text = self.post_text("/children/1/deed", {"type": "good"})     # Мария: 5 -> 6
        self.assertIn("flash-success", text)
        self.assertIn("<strong>6</strong>", text)
        self.assertEqual(self.saved().find_child(1).behavior, 6)

    def test_bad_deed_removes_a_point_and_can_make_a_child_naughty(self):
        self.post_text("/children/5/deed", {"type": "bad"})              # Никола: 0 -> -1
        child = self.saved().find_child(5)
        self.assertEqual(child.behavior, -1)
        self.assertFalse(child.is_nice)
        self.assertIn("лошо дете", self.get_text("/children/5"))

    def test_invalid_deed_type_shows_error(self):
        text = self.post_text("/children/1/deed", {"type": "ugly"})
        self.assertIn("flash-error", text)
        self.assertEqual(self.saved().find_child(1).behavior, 5)

    def test_deed_for_missing_child_is_404(self):
        self.post_text("/children/999/deed", {"type": "good"}, status=404)

    def test_deed_route_rejects_get(self):
        self.assertEqual(self.client.get("/children/1/deed").status_code, 405)

    def test_detail_page_has_both_buttons(self):
        text = self.get_text("/children/1")
        self.assertIn('value="good"', text)
        self.assertIn('value="bad"', text)


class LetterTests(RouteTestCase):

    def test_letter_page_marks_current_wishes(self):
        text = self.get_text("/children/1/letter")                       # Мария: 2, 5, 8
        self.assertEqual(text.count("checked"), 3)

    def test_unsuitable_toy_is_disabled(self):
        text = self.get_text("/children/2/letter")  # Иван е на 5, Дрон е за 10+
        self.assertIn("disabled", text)
        self.assertIn("не е подходящ за възраст 5 г.", text)

    def test_choose_wishes_saves_them(self):
        text = self.post_text("/children/6/letter", {"gifts": ["1", "7"]})    # Теодора, 10 г.
        self.assertIn("flash-success", text)
        self.assertEqual([g.id for g in self.saved().find_child(6).wishes], [1, 7])

    def test_fourth_wish_is_rejected_and_old_wishes_stay(self):
        text = self.post_text("/children/1/letter", {"gifts": ["1", "2", "4", "5"]})
        self.assertIn("flash-error", text)
        self.assertIn("повече от 3", text)
        self.assertEqual([g.id for g in self.saved().find_child(1).wishes], [2, 5, 8])

    def test_too_young_for_toy_is_rejected(self):
        text = self.post_text("/children/2/letter", {"gifts": ["3"]})         # Дрон за Иван (5 г.)
        self.assertIn("flash-error", text)
        self.assertIn("не е подходящ", text)
        self.assertEqual([g.id for g in self.saved().find_child(2).wishes], [1, 7])

    def test_unknown_gift_is_rejected(self):
        text = self.post_text("/children/1/letter", {"gifts": ["999"]})
        self.assertIn("flash-error", text)

    def test_empty_letter_clears_wishes(self):
        self.post_text("/children/1/letter", {})
        self.assertEqual(self.saved().find_child(1).wishes, [])

    def test_naughty_child_sees_a_warning_about_coal(self):
        self.assertIn("въглен", self.get_text("/children/3/letter"))        # Георги

    def test_letter_for_missing_child_is_404(self):
        self.get_text("/children/999/letter", status=404)
        self.post_text("/children/999/letter", {"gifts": ["1"]}, status=404)


class ReportPageTests(RouteTestCase):

    def test_report_shows_totals_from_the_demo_data(self):
        text = self.get_text("/report")
        self.assertIn("21.1 ч.", text)            # общо време (проверено на ръка)
        self.assertIn("273.00 лв.", text)         # обща стойност
        self.assertIn("Добри деца (5)", text)
        self.assertIn("Лоши деца (1)", text)

    def test_naughty_child_gets_coal_and_nice_children_get_their_wishes(self):
        text = self.get_text("/report")
        self.assertIn("🪨 Въглен", text)
        self.assertIn("Конструктор", text)        # желание на Мария
        self.assertIn("не е написало писмо", text)  # Теодора няма писмо

    def test_report_shows_gifts_per_category(self):
        text = self.get_text("/report")
        for name in ("Играчка", "Книга", "Сладкиш", "Въглен"):
            self.assertIn(name, text)
        self.assertIn('value="44"', text)         # 4 от 9 подаръка са играчки

    def test_report_is_updated_after_a_bad_deed(self):
        self.post_text("/children/5/deed", {"type": "bad"})     # Никола става лош: мече -> въглен
        text = self.get_text("/report")
        self.assertIn("Лоши деца (2)", text)
        self.assertIn("18.2 ч.", text)            # 21.1 - 3 + 0.1
        self.assertIn("248.10 лв.", text)         # 273.00 - 24.90

    def test_empty_workshop_shows_a_friendly_message(self):
        empty_path = os.path.join(self.folder.name, "empty.json")
        workshop.switch_storage(JsonStorage(empty_path))
        text = self.get_text("/report")
        self.assertIn("Все още няма деца", text)

    def test_menu_links_to_the_report(self):
        self.assertIn('href="/report"', self.get_text("/"))


class RouteAndBonusPageTests(RouteTestCase):

    def test_route_page_groups_children_by_city(self):
        text = self.get_text("/route")
        for city in ("Бургас", "Варна", "Пловдив", "София"):
            self.assertIn(city, text)
        self.assertLess(text.index("Бургас"), text.index("Пловдив"))        # по азбучен ред
        self.assertIn("2 деца", text)  # София и Пловдив имат по двама
        self.assertIn("1 дете", text)

    def test_route_page_without_children(self):
        workshop.switch_storage(JsonStorage(os.path.join(self.folder.name, "empty.json")))
        self.assertIn("няма и маршрут", self.get_text("/route"))

    def test_menu_links_to_the_route(self):
        self.assertIn('href="/route"', self.get_text("/"))

    def test_report_shows_the_sleigh_load(self):
        text = self.get_text("/report")
        self.assertIn("6.08 кг", text)                                      # проверено на ръка
        self.assertIn("Всички подаръци се побират", text)
        self.assertIn('value="76"', text)                                   # 6.08 от 8 кг

    def test_report_shows_every_elf_with_hours(self):
        text = self.get_text("/report")
        for name in ("Ели", "Бук", "Сладко", "Помощник"):
            self.assertIn(name, text)
        self.assertIn("Играчка · 12 ч.", text)                              # Ели: 4 играчки по 3 ч.
        self.assertIn("Книга · 8 ч.", text)                                 # Бук: 3 ч. + 5 ч.

    def test_catalog_shows_the_weight(self):
        self.assertIn("0.45 кг", self.get_text("/gifts"))                   # Приказки за лека нощ


class AllRoutesTests(RouteTestCase):
    """Всички маршрути от точка 7 на заданието отговарят."""

    def test_every_get_route_responds(self):
        for url in ("/", "/gifts", "/gifts?category=Книга", "/gifts/new", "/children",
                    "/children/new", "/children/1", "/children/1/letter", "/report", "/route"):
            with self.subTest(url=url):
                self.get_text(url)

    def test_every_post_route_responds(self):
        posts = [("/gifts/new", {"type": "Книга", "name": "Х", "price": "1", "pages": "10"}),
                 ("/children/new", {"name": "Х", "age": "5", "city": "Русе"}),
                 ("/children/1/deed", {"type": "good"}),
                 ("/children/1/letter", {"gifts": ["1"]})]
        for url, data in posts:
            with self.subTest(url=url):
                self.post_text(url, data)


if __name__ == "__main__":
    unittest.main()
