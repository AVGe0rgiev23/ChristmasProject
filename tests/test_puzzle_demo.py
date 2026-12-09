"""Доказва, че нов вид подарък работи БЕЗ промяна във Workshop (бонус "Нов вид подарък")."""
import importlib.util
import os
import tempfile
import unittest
from unittest import mock

from models.storage import GIFT_TYPES, JsonStorage
from models.workshop import Workshop

DEMO_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "docs", "puzzle_demo.py")


def load_puzzle_class():
    spec = importlib.util.spec_from_file_location("puzzle_demo", DEMO_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Puzzle


class PuzzleDemoTests(unittest.TestCase):

    def setUp(self):
        self.Puzzle = load_puzzle_class()
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "workshop.json")
        # единственото "регистриране" на новия вид - един ред в регистъра
        patcher = mock.patch.dict(GIFT_TYPES, {"Пъзел": self.Puzzle})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.workshop = Workshop(JsonStorage(self.path))

    def tearDown(self):
        self.folder.cleanup()

    def test_puzzle_is_a_gift_with_its_own_behaviour(self):
        puzzle = self.Puzzle(1, "Пъзел Космос", 25, 1000)
        self.assertEqual(puzzle.category(), "Пъзел")
        self.assertEqual(puzzle.production_time(), 3)           # 1 + 1000 // 500
        self.assertAlmostEqual(puzzle.weight(), 0.5)
        self.assertEqual(str(puzzle), "Пъзел Космос (Пъзел) – 3 ч.")

    def test_puzzle_validates_its_pieces(self):
        for bad in (0, -1, "много", None):
            with self.assertRaises(ValueError):
                self.Puzzle(1, "Пъзел", 25, bad)

    def test_form_offers_the_new_kind_automatically(self):
        self.assertEqual(self.workshop.gift_types()["Пъзел"], {"pieces": "Брой части"})

    def test_workshop_works_with_the_new_kind_unchanged(self):
        child = self.workshop.add_child("Мария", 7, "София")
        self.workshop.add_gift("Играчка", "Мече", 20, {"min_age": 3})
        self.workshop.add_gift("Пъзел", "Пъзел Космос", 25, {"pieces": "1000"})
        self.workshop.write_letter(child.id, [1, 2])

        report = self.workshop.report()
        self.assertEqual(report["by_category"], {"Играчка": 1, "Пъзел": 1})
        self.assertEqual(report["total_hours"], 3 + 3)          # играчка 3 ч. + пъзел 3 ч.
        self.assertEqual(report["total_price"], 45.0)
        self.assertAlmostEqual(report["sleigh"]["load_kg"], 1.5)
        # няма елф за "Пъзел", затова го поема помощникът
        helper = [entry for entry in report["elves"] if entry["elf"].name == "Помощник"][0]
        self.assertEqual([g.name for g in helper["gifts"]], ["Пъзел Космос"])

    def test_new_kind_survives_save_and_load(self):
        self.workshop.add_gift("Пъзел", "Пъзел Космос", 25, {"pieces": "1000"})
        again = Workshop(JsonStorage(self.path))
        self.assertEqual(again.gifts[0].category(), "Пъзел")
        self.assertEqual(again.gifts[0].pieces, 1000)

    def test_invalid_puzzle_is_rejected_by_the_workshop(self):
        with self.assertRaises(ValueError):
            self.workshop.add_gift("Пъзел", "Пъзел", 25, {"pieces": "0"})
        self.assertEqual(self.workshop.gifts, [])


if __name__ == "__main__":
    unittest.main()
