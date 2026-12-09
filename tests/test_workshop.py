"""Тестове за Workshop (бизнес логиката) и за истинския файл с демо данни."""
import os
import tempfile
import unittest
from datetime import date

from models.storage import JsonStorage
from models.workshop import Workshop

SEED_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "data", "workshop.json")


class WorkshopTestCase(unittest.TestCase):
    """Общ базов клас: всеки тест работи с нов временен файл."""

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "workshop.json")
        self.workshop = Workshop(JsonStorage(self.path))

    def tearDown(self):
        self.folder.cleanup()

    def restart(self):
        """Симулира рестарт на сървъра - нов Workshop над същия файл."""
        return Workshop(JsonStorage(self.path))


class ChildTests(WorkshopTestCase):

    def test_add_child_persists_after_restart(self):
        self.workshop.add_child("Мария", "7", "София")
        again = self.restart()
        self.assertEqual([c.name for c in again.children], ["Мария"])
        self.assertEqual(again.children[0].age, 7)

    def test_invalid_child_is_rejected_and_not_saved(self):
        with self.assertRaises(ValueError):
            self.workshop.add_child("Иван", "99", "Русе")
        with self.assertRaises(ValueError):
            self.workshop.add_child("", "5", "Русе")
        self.assertEqual(self.workshop.children, [])
        self.assertFalse(os.path.exists(self.path))

    def test_ids_are_unique_and_increasing(self):
        first = self.workshop.add_child("А", 5, "Варна")
        second = self.workshop.add_child("Б", 6, "Варна")
        self.assertEqual((first.id, second.id), (1, 2))

    def test_find_child(self):
        child = self.workshop.add_child("А", 5, "Варна")
        self.assertIs(self.workshop.find_child(child.id), child)
        self.assertIsNone(self.workshop.find_child(999))

    def test_children_property_returns_a_copy(self):
        self.workshop.add_child("А", 5, "Варна")
        self.workshop.children.clear()
        self.assertEqual(len(self.workshop.children), 1)


class GiftTests(WorkshopTestCase):

    def test_add_each_kind_of_gift(self):
        self.workshop.add_gift("Играчка", "Мече", "20", {"min_age": "3"})
        self.workshop.add_gift("Книга", "Приказки", "15.5", {"pages": "250"})
        self.workshop.add_gift("Сладкиш", "Шоколад", "2", {"weight_g": "100"})
        again = self.restart()
        self.assertEqual([g.category() for g in again.gifts], ["Играчка", "Книга", "Сладкиш"])

    def test_unknown_kind_raises(self):
        with self.assertRaises(ValueError):
            self.workshop.add_gift("Ракета", "X", 1, {})

    def test_invalid_fields_raise_value_error(self):
        bad_cases = [
            ("Играчка", "Мече", "-5", {"min_age": "3"}),      # отрицателна цена
            ("Играчка", "Мече", "abc", {"min_age": "3"}),     # цената не е число
            ("Играчка", "", "5", {"min_age": "3"}),           # празно име
            ("Играчка", "Мече", "5", {"min_age": "20"}),      # възраст извън 0..14
            ("Играчка", "Мече", "5", {}),                     # липсва полето
            ("Книга", "Книга", "5", {"pages": "0"}),          # 0 страници
            ("Книга", "Книга", "5", {"pages": "много"}),      # не е число
            ("Сладкиш", "Бонбон", "5", {"weight_g": "-1"}),   # отрицателно тегло
        ]
        for kind, name, price, extra in bad_cases:
            with self.subTest(kind=kind, name=name, price=price, extra=extra):
                with self.assertRaises(ValueError):
                    self.workshop.add_gift(kind, name, price, extra)
        self.assertEqual(self.workshop.gifts, [])

    def test_gift_types_describe_the_form_fields(self):
        types = self.workshop.gift_types()
        self.assertEqual(set(types), {"Играчка", "Книга", "Сладкиш"})
        self.assertIn("min_age", types["Играчка"])

    def test_filter_by_category(self):
        self.workshop.add_gift("Играчка", "Мече", 20, {"min_age": 3})
        self.workshop.add_gift("Книга", "Приказки", 15, {"pages": 100})
        self.assertEqual([g.name for g in self.workshop.filter_gifts("Книга")], ["Приказки"])
        self.assertEqual(len(self.workshop.filter_gifts()), 2)
        self.assertEqual(self.workshop.filter_gifts("Несъществуваща"), [])

    def test_sort_by_price_uses_lt(self):
        self.workshop.add_gift("Играчка", "Скъпо", 50, {"min_age": 3})
        self.workshop.add_gift("Книга", "Евтино", 5, {"pages": 100})
        self.workshop.add_gift("Сладкиш", "Средно", 20, {"weight_g": 100})
        names = [g.name for g in self.workshop.filter_gifts(sort_by="price")]
        self.assertEqual(names, ["Евтино", "Средно", "Скъпо"])


class DeedAndLetterTests(WorkshopTestCase):

    def setUp(self):
        super().setUp()
        self.child = self.workshop.add_child("Мария", 7, "София")
        self.bear = self.workshop.add_gift("Играчка", "Мече", 20, {"min_age": 3})
        self.book = self.workshop.add_gift("Книга", "Приказки", 15, {"pages": 250})
        self.sweet = self.workshop.add_gift("Сладкиш", "Шоколад", 2, {"weight_g": 100})
        self.robot = self.workshop.add_gift("Играчка", "Робот", 50, {"min_age": 8})

    def test_deeds_change_behavior_and_persist(self):
        self.workshop.record_deed(self.child.id, "good")
        self.workshop.record_deed(self.child.id, "good")
        self.workshop.record_deed(self.child.id, "bad")
        self.assertEqual(self.restart().find_child(self.child.id).behavior, 1)

    def test_bad_deed_input_raises(self):
        with self.assertRaises(ValueError):
            self.workshop.record_deed(self.child.id, "ugly")
        with self.assertRaises(ValueError):
            self.workshop.record_deed(999, "good")

    def test_write_letter_saves_wishes(self):
        self.workshop.write_letter(self.child.id, ["1", "3"])       # id-та идват като текст
        wishes = self.restart().find_child(self.child.id).wishes
        self.assertEqual([w.name for w in wishes], ["Мече", "Шоколад"])

    def test_letter_replaces_old_wishes(self):
        self.workshop.write_letter(self.child.id, [self.bear.id])
        self.workshop.write_letter(self.child.id, [self.book.id])
        self.assertEqual([w.name for w in self.child.wishes], ["Приказки"])

    def test_fourth_wish_is_rejected_and_old_wishes_stay(self):
        self.workshop.write_letter(self.child.id, [self.bear.id])
        with self.assertRaises(ValueError):
            self.workshop.write_letter(self.child.id, [1, 2, 3, 4])
        self.assertEqual([w.name for w in self.child.wishes], ["Мече"])

    def test_too_young_for_the_toy(self):
        with self.assertRaises(ValueError):
            self.workshop.write_letter(self.child.id, [self.robot.id])     # 7 < 8
        self.assertEqual(self.child.wishes, [])

    def test_unknown_gift_in_letter(self):
        with self.assertRaises(ValueError):
            self.workshop.write_letter(self.child.id, ["999"])
        with self.assertRaises(ValueError):
            self.workshop.write_letter(self.child.id, ["abc"])

    def test_nice_child_gets_wishes_naughty_child_gets_coal(self):
        self.workshop.write_letter(self.child.id, [self.bear.id, self.book.id])
        self.assertEqual([g.name for g in self.workshop.gifts_for(self.child)],
                         ["Мече", "Приказки"])
        self.workshop.record_deed(self.child.id, "bad")        # 0 -> -1: вече е лошо
        self.assertEqual([g.category() for g in self.workshop.gifts_for(self.child)],
                         ["Въглен"])


class ReportTests(WorkshopTestCase):

    def test_empty_workshop_report(self):
        report = self.workshop.report()
        self.assertEqual(report["total_hours"], 0)
        self.assertEqual(report["total_price"], 0)
        self.assertEqual(report["by_category"], {})
        self.assertEqual(report["category_bars"], [])

    def test_report_numbers(self):
        nice = self.workshop.add_child("Добро", 8, "София")
        naughty = self.workshop.add_child("Лошо", 8, "Варна")
        self.workshop.add_gift("Играчка", "Мече", 20, {"min_age": 3})            # 3 ч.
        self.workshop.add_gift("Книга", "Приказки", 10, {"pages": 250})          # 1 + 2 = 3 ч.
        self.workshop.write_letter(nice.id, [1, 2])
        self.workshop.write_letter(naughty.id, [1])
        self.workshop.record_deed(naughty.id, "bad")                              # става лошо

        report = self.workshop.report()
        self.assertEqual([c.name for c in report["nice"]], ["Добро"])
        self.assertEqual([c.name for c in report["naughty"]], ["Лошо"])
        # Добро: Мече + Приказки; Лошо: въглен
        self.assertEqual(report["gift_count"], 3)
        self.assertEqual(report["total_hours"], 3 + 3 + 0.1)
        self.assertEqual(report["total_price"], 30.0)
        self.assertEqual(report["by_category"], {"Играчка": 1, "Книга": 1, "Въглен": 1})
        self.assertEqual([bar["percent"] for bar in report["category_bars"]], [33, 33, 33])

    def test_deliveries_list_every_child(self):
        self.workshop.add_child("А", 5, "Русе")
        self.workshop.add_child("Б", 6, "Русе")
        self.assertEqual(len(self.workshop.report()["deliveries"]), 2)


class ChristmasTests(WorkshopTestCase):

    def test_days_to_christmas(self):
        self.assertEqual(self.workshop.days_to_christmas(date(2026, 12, 9)), 16)
        self.assertEqual(self.workshop.days_to_christmas(date(2026, 12, 24)), 1)
        self.assertEqual(self.workshop.days_to_christmas(date(2026, 12, 25)), 0)

    def test_after_christmas_counts_to_next_year(self):
        self.assertEqual(self.workshop.days_to_christmas(date(2026, 12, 26)), 364)


class SeedDataTests(unittest.TestCase):
    """Проверява ИСТИНСКИЯ data/workshop.json (само чете - не записва)."""

    def setUp(self):
        self.workshop = Workshop(JsonStorage(SEED_PATH))

    def test_seed_meets_the_assignment(self):
        self.assertGreaterEqual(len(self.workshop.children), 5)
        self.assertGreaterEqual(len(self.workshop.gifts), 8)

    def test_seed_covers_the_interesting_cases(self):
        report = self.workshop.report()
        self.assertTrue(report["naughty"])                                   # има лошо дете
        self.assertTrue(any(len(c.wishes) == 3 for c in self.workshop.children))
        self.assertEqual({g.category() for g in self.workshop.gifts},
                         {"Играчка", "Книга", "Сладкиш"})
        self.assertIn("Въглен", report["by_category"])

    def test_seed_report_matches_hand_calculation(self):
        report = self.workshop.report()
        self.assertEqual(report["gift_count"], 9)
        self.assertEqual(report["total_hours"], 21.1)
        self.assertEqual(report["total_price"], 273.0)


if __name__ == "__main__":
    unittest.main()
