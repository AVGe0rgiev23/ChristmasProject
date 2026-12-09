"""Тестове за бонус задачите: теглото на подаръците, шейната, елфите и маршрута."""
import os
import tempfile
import unittest

from models.elf import Elf
from models.gift import Toy, Book, Sweet, Coal
from models.sleigh import Sleigh
from models.storage import JsonStorage
from models.workshop import Workshop


class WeightTests(unittest.TestCase):

    def test_every_kind_has_its_own_weight(self):
        self.assertEqual(Toy(1, "Мече", 20, 3).weight(), 1.0)
        self.assertAlmostEqual(Book(2, "Приказки", 15, 250).weight(), 0.45)
        self.assertAlmostEqual(Sweet(3, "Шоколад", 2, 150).weight(), 0.15)
        self.assertEqual(Coal().weight(), 0.5)

    def test_weights_are_added_up_polymorphically(self):
        gifts = [Toy(1, "Мече", 20, 3), Sweet(3, "Шоколад", 2, 500), Coal()]
        self.assertAlmostEqual(sum(gift.weight() for gift in gifts), 2.0)


class SleighTests(unittest.TestCase):

    def test_loads_gifts_until_full(self):
        sleigh = Sleigh(2.5)
        sleigh.load(Toy(1, "Мече", 20, 3))
        sleigh.load(Toy(2, "Кола", 20, 3))
        self.assertEqual(sleigh.load_kg, 2.0)
        self.assertEqual(sleigh.free_kg, 0.5)
        self.assertEqual(sleigh.percent_full, 80)

    def test_refuses_a_gift_over_capacity_and_keeps_the_load(self):
        sleigh = Sleigh(1.5)
        sleigh.load(Toy(1, "Мече", 20, 3))
        with self.assertRaises(ValueError) as context:
            sleigh.load(Toy(2, "Кола", 20, 3))
        self.assertIn("не се побира", str(context.exception))
        self.assertEqual(len(sleigh.gifts), 1)
        self.assertEqual(sleigh.load_kg, 1.0)

    def test_exactly_full_is_allowed(self):
        sleigh = Sleigh(1.0)
        sleigh.load(Toy(1, "Мече", 20, 3))
        self.assertEqual(sleigh.free_kg, 0)
        self.assertEqual(sleigh.percent_full, 100)

    def test_capacity_is_validated(self):
        for bad in (0, -5, "много", None):
            with self.assertRaises(ValueError):
                Sleigh(bad)

    def test_gifts_property_returns_a_copy(self):
        sleigh = Sleigh(5)
        sleigh.gifts.append(Coal())
        self.assertEqual(sleigh.gifts, [])


class ElfTests(unittest.TestCase):

    def test_specialist_accepts_only_its_kind(self):
        elf = Elf("Ели", "Играчка")
        elf.assign(Toy(1, "Мече", 20, 3))
        with self.assertRaises(ValueError):
            elf.assign(Book(2, "Приказки", 15, 100))
        self.assertEqual(len(elf.assigned), 1)

    def test_helper_accepts_everything(self):
        elf = Elf("Помощник")
        elf.assign(Coal())
        elf.assign(Book(2, "Приказки", 15, 250))
        self.assertEqual(elf.hours, 3.1)

    def test_hours_are_the_sum_of_production_times(self):
        elf = Elf("Бук", "Книга")
        elf.assign(Book(1, "А", 1, 250))      # 3 ч.
        elf.assign(Book(2, "Б", 1, 480))      # 5 ч.
        self.assertEqual(elf.hours, 8)

    def test_empty_name_raises(self):
        for bad in ("", "  ", None):
            with self.assertRaises(ValueError):
                Elf(bad, "Книга")

    def test_assigned_returns_a_copy(self):
        elf = Elf("Помощник")
        elf.assigned.append(Coal())
        self.assertEqual(elf.assigned, [])

    def test_str(self):
        self.assertEqual(str(Elf("Ели", "Играчка")), "Ели (Играчка)")
        self.assertEqual(str(Elf("Помощник")), "Помощник (помощник)")


class WorkshopBonusTests(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "workshop.json")

    def tearDown(self):
        self.folder.cleanup()

    def workshop(self, **options):
        return Workshop(JsonStorage(self.path), **options)

    def test_children_are_grouped_by_city_in_alphabetical_order(self):
        workshop = self.workshop()
        for name, city in (("Яна", "София"), ("Ана", "Варна"), ("Бо", "София"), ("Ив", "Бургас")):
            workshop.add_child(name, 5, city)
        stops = workshop.children_by_city()
        self.assertEqual([stop["city"] for stop in stops], ["Бургас", "Варна", "София"])
        self.assertEqual([child.name for child in stops[2]["children"]], ["Бо", "Яна"])

    def test_no_children_means_no_stops(self):
        self.assertEqual(self.workshop().children_by_city(), [])

    def test_pack_sleigh_leaves_behind_what_does_not_fit(self):
        workshop = self.workshop(sleigh_max_kg=2.5)
        gifts = [Toy(i, f"Играчка {i}", 1, 3) for i in range(1, 4)]      # 3 x 1 кг
        sleigh, left_behind = workshop.pack_sleigh(gifts)
        self.assertEqual(len(sleigh.gifts), 2)
        self.assertEqual([gift.id for gift in left_behind], [3])

    def test_elves_get_their_specialty_and_work_is_balanced(self):
        workshop = self.workshop()
        gifts = [Toy(1, "А", 1, 3), Book(2, "Б", 1, 250), Sweet(3, "В", 1, 100), Coal()]
        elves = {elf.name: elf for elf in workshop.assign_to_elves(gifts)}
        self.assertEqual([g.name for g in elves["Ели"].assigned], ["А"])
        self.assertEqual([g.name for g in elves["Бук"].assigned], ["Б"])
        self.assertEqual([g.name for g in elves["Сладко"].assigned], ["В"])
        self.assertEqual([g.category() for g in elves["Помощник"].assigned], ["Въглен"])

    def test_every_gift_is_assigned_exactly_once(self):
        workshop = self.workshop()
        gifts = [Toy(i, f"И{i}", 1, 3) for i in range(1, 8)] + [Coal(), Coal()]
        elves = workshop.assign_to_elves(gifts)
        self.assertEqual(sum(len(elf.assigned) for elf in elves), len(gifts))

    def test_report_contains_sleigh_and_elves(self):
        workshop = self.workshop(sleigh_max_kg=1.0)
        child = workshop.add_child("Мария", 7, "София")
        workshop.add_gift("Играчка", "Мече", 20, {"min_age": 3})
        workshop.add_gift("Играчка", "Кола", 20, {"min_age": 3})
        workshop.write_letter(child.id, [1, 2])
        report = workshop.report()
        self.assertEqual(report["sleigh"]["loaded_count"], 1)
        self.assertEqual([g.name for g in report["sleigh"]["left_behind"]], ["Кола"])
        self.assertEqual(report["sleigh"]["percent"], 100)
        self.assertEqual(sum(entry["hours"] for entry in report["elves"]), report["total_hours"])


if __name__ == "__main__":
    unittest.main()
