"""Тестове за модела на подаръците (без Flask)."""
import unittest

from models.gift import Gift, Toy, Book, Sweet, Coal
from models.child import Child


class GiftTests(unittest.TestCase):

    def test_gift_is_abstract(self):
        with self.assertRaises(TypeError):
            Gift(1, "Нещо", 5)

    def test_categories_and_production_time(self):
        self.assertEqual(Toy(1, "Мече", 20, 3).category(), "Играчка")
        self.assertEqual(Toy(1, "Мече", 20, 3).production_time(), 3)
        self.assertEqual(Book(2, "Приказки", 15, 250).production_time(), 3)  # 1 + 250 // 100
        self.assertEqual(Sweet(3, "Шоколад", 2, 100).production_time(), 0.5)
        self.assertEqual(Coal().production_time(), 0.1)

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            Toy(1, "Мече", -5, 3)

    def test_price_must_be_a_number(self):
        with self.assertRaises(ValueError):
            Toy(1, "Мече", "abc", 3)

    def test_empty_name_raises(self):
        with self.assertRaises(ValueError):
            Book(1, "   ", 10, 100)

    def test_missing_name_raises_instead_of_becoming_none_text(self):
        with self.assertRaises(ValueError):
            Toy(1, None, 10, 3)

    def test_setter_validates_later_changes_too(self):
        toy = Toy(1, "Мече", 20, 3)
        with self.assertRaises(ValueError):
            toy.price = -1
        self.assertEqual(toy.price, 20)        # старата стойност е запазена

    def test_toy_min_age(self):
        toy = Toy(1, "Конструктор", 30, 5)
        self.assertFalse(toy.is_suitable_for(4))
        self.assertTrue(toy.is_suitable_for(5))
        self.assertTrue(Book(2, "Книга", 10, 100).is_suitable_for(1))

    def test_polymorphism_on_mixed_list(self):
        gifts = [Toy(1, "Мече", 20, 3), Book(2, "Приказки", 15, 250),
                 Sweet(3, "Шоколад", 2, 100), Coal()]
        categories = [g.category() for g in gifts]     # едно и също извикване
        self.assertEqual(categories, ["Играчка", "Книга", "Сладкиш", "Въглен"])
        self.assertEqual(sum(g.production_time() for g in gifts), 3 + 3 + 0.5 + 0.1)

    def test_str_differs_per_class(self):
        self.assertEqual(str(Sweet(3, "Шоколад", 2, 100)), "Шоколад (Сладкиш) – 0.5 ч.")
        self.assertEqual(str(Toy(1, "Мече", 20, 3)), "Мече (Играчка) – 3 ч.")

    def test_sorted_uses_lt(self):
        a, b, c = Toy(1, "A", 30, 3), Book(2, "B", 10, 100), Sweet(3, "C", 20, 50)
        self.assertEqual([g.name for g in sorted([a, b, c])], ["B", "C", "A"])

    def test_to_dict_uses_super(self):
        data = Toy(1, "Мече", 20, 3).to_dict()
        self.assertEqual(data, {"id": 1, "type": "Играчка", "name": "Мече",
                                "price": 20.0, "min_age": 3})


class ChildTests(unittest.TestCase):

    def setUp(self):
        """Изпълнява се преди всеки тест - свежи обекти."""
        self.child = Child(1, "Мария", 7, "София")
        self.bear = Toy(1, "Мече", 20, 3)
        self.book = Book(2, "Приказки", 15, 250)
        self.sweet = Sweet(3, "Шоколад", 2, 100)
        self.robot = Toy(4, "Робот", 50, 8)

    def test_valid_ages_are_accepted(self):
        self.assertEqual(Child(2, "А", 1, "Варна").age, 1)
        self.assertEqual(Child(3, "Б", 14, "Варна").age, 14)

    def test_invalid_age_raises(self):
        for bad in (0, 15, -3, "abc", None):
            with self.assertRaises(ValueError):
                Child(9, "Иван", bad, "Русе")

    def test_age_setter_validates_later_changes(self):
        with self.assertRaises(ValueError):
            self.child.age = 20
        self.assertEqual(self.child.age, 7)

    def test_empty_name_or_city_raises(self):
        with self.assertRaises(ValueError):
            Child(9, "  ", 5, "Русе")
        with self.assertRaises(ValueError):
            Child(9, "Иван", 5, "")

    def test_missing_name_or_city_raises(self):
        with self.assertRaises(ValueError):
            Child(9, None, 5, "Русе")
        with self.assertRaises(ValueError):
            Child(9, "Иван", 5, None)

    def test_mood_percent_is_clamped_between_0_and_100(self):
        self.assertEqual(self.child.mood_percent, 50)          # 0 точки = средата
        for _ in range(4):
            self.child.add_good_deed()
        self.assertEqual(self.child.mood_percent, 70)
        for _ in range(100):
            self.child.add_good_deed()
        self.assertEqual(self.child.mood_percent, 100)
        for _ in range(300):
            self.child.add_bad_deed()
        self.assertEqual(self.child.mood_percent, 0)

    def test_free_slots_counts_remaining_wishes(self):
        self.assertEqual(self.child.free_slots, 3)
        self.child.add_wish(self.bear)
        self.assertEqual(self.child.free_slots, 2)
        self.child.add_wish(self.book)
        self.child.add_wish(self.sweet)
        self.assertEqual(self.child.free_slots, 0)

    def test_behavior_is_read_only(self):
        with self.assertRaises(AttributeError):
            self.child.behavior = 100

    def test_deeds_change_behavior(self):
        self.child.add_good_deed()
        self.child.add_good_deed()
        self.child.add_bad_deed()
        self.assertEqual(self.child.behavior, 1)

    def test_is_nice_threshold(self):
        self.assertTrue(self.child.is_nice)           # 0 точки = добро
        self.child.add_bad_deed()
        self.assertFalse(self.child.is_nice)          # -1 = лошо

    def test_max_three_wishes(self):
        for gift in (self.bear, self.book, self.sweet):
            self.child.add_wish(gift)
        with self.assertRaises(ValueError):
            self.child.add_wish(Toy(9, "Кола", 10, 3))
        self.assertEqual(len(self.child.wishes), 3)

    def test_too_young_for_toy(self):
        with self.assertRaises(ValueError):
            self.child.add_wish(self.robot)           # детето е на 7, играчката е за 8+
        self.assertEqual(self.child.wishes, [])

    def test_duplicate_wish_raises(self):
        self.child.add_wish(self.bear)
        with self.assertRaises(ValueError):
            self.child.add_wish(self.bear)

    def test_wishes_returns_a_copy(self):
        self.child.add_wish(self.bear)
        self.child.wishes.append(self.book)           # промяна на копието
        self.assertEqual(len(self.child.wishes), 1)

    def test_to_dict_stores_wish_ids(self):
        self.child.add_wish(self.bear)
        self.child.add_good_deed()
        self.assertEqual(self.child.to_dict(), {"id": 1, "name": "Мария", "age": 7,
                         "city": "София", "behavior": 1, "wishes": [1]})


if __name__ == "__main__":
    unittest.main()
