"""Workshop: цялата бизнес логика на работилницата (абстракцията за контролерите)."""
from datetime import date

from models.child import Child
from models.gift import Coal
from models.storage import GIFT_TYPES


class Workshop:
    """Управлява децата и подаръците. Контролерите викат само методите му."""

    def __init__(self, storage):
        self.__storage = storage
        self._children, self._gifts = storage.load()

    def switch_storage(self, storage):
        """Сменя хранилището и зарежда данните от него (използва се най-вече в тестовете)."""
        self.__storage = storage
        self._children, self._gifts = storage.load()

    # ---------- Достъп (копия, за да не се променят списъците отвън) ----------
    @property
    def children(self):
        return list(self._children)

    @property
    def gifts(self):
        return list(self._gifts)

    def gift_types(self):
        """Видовете подаръци, които могат да се добавят: {вид: {поле: етикет}}."""
        return {kind: cls.EXTRA_FIELDS for kind, cls in GIFT_TYPES.items()}

    # ---------- Търсене ----------
    def find_child(self, child_id):
        for child in self._children:
            if child.id == child_id:
                return child
        return None

    def find_gift(self, gift_id):
        for gift in self._gifts:
            if gift.id == gift_id:
                return gift
        return None

    # ---------- Добавяне ----------
    def add_child(self, name, age, city):
        child = Child(self.__next_id(self._children), name, age, city)   # валидира се в Child
        self._children.append(child)
        self.__save()
        return child

    def add_gift(self, kind, name, price, extra=None):
        """extra - речник със суровите стойности на допълнителните полета на вида."""
        gift_class = GIFT_TYPES.get(kind)
        if gift_class is None:
            raise ValueError("Непознат вид подарък.")
        extra = extra or {}
        fields = {field: extra.get(field) for field in gift_class.EXTRA_FIELDS}
        gift = gift_class(self.__next_id(self._gifts), name, price, **fields)
        self._gifts.append(gift)
        self.__save()
        return gift

    # ---------- Дела и писмо ----------
    def record_deed(self, child_id, kind):
        child = self.find_child(child_id)
        if child is None:
            raise ValueError("Няма такова дете.")
        if kind == "good":
            child.add_good_deed()
        elif kind == "bad":
            child.add_bad_deed()
        else:
            raise ValueError("Непознат вид дело.")
        self.__save()
        return child

    def write_letter(self, child_id, gift_ids):
        """Заменя желанията на детето с избраните подаръци (до 3, подходящи за възрастта)."""
        child = self.find_child(child_id)
        if child is None:
            raise ValueError("Няма такова дете.")
        gifts = []
        for raw_id in gift_ids:
            try:
                gift = self.find_gift(int(raw_id))
            except (TypeError, ValueError):
                gift = None
            if gift is None:
                raise ValueError("Избран е несъществуващ подарък.")
            gifts.append(gift)
        child.set_wishes(gifts)
        self.__save()

    def gifts_for(self, child):
        """Добрите деца получават желанията си, лошите - въглен."""
        if child.is_nice:
            return child.wishes
        return [Coal()]

    # ---------- Каталог ----------
    def filter_gifts(self, category=None, sort_by=None):
        gifts = self.gifts
        if category:
            gifts = [gift for gift in gifts if gift.category() == category]
        if sort_by == "price":
            gifts = sorted(gifts)                  # използва Gift.__lt__
        return gifts

    # ---------- Начална страница ----------
    def days_to_christmas(self, today=None):
        today = today or date.today()
        christmas = date(today.year, 12, 25)
        if today > christmas:
            christmas = date(today.year + 1, 12, 25)
        return (christmas - today).days

    # ---------- Отчет ----------
    def report(self):
        deliveries = [{"child": child, "gifts": self.gifts_for(child)}
                      for child in self._children]
        all_gifts = [gift for delivery in deliveries for gift in delivery["gifts"]]

        by_category = {}
        for gift in all_gifts:                    # полиморфизъм: всеки клас връща своя вид
            name = gift.category()
            by_category[name] = by_category.get(name, 0) + 1

        total = len(all_gifts)
        category_bars = [
            {"name": name, "count": count,
             "percent": round(count * 100 / total) if total else 0}
            for name, count in by_category.items()
        ]
        return {
            "nice": [child for child in self._children if child.is_nice],
            "naughty": [child for child in self._children if not child.is_nice],
            "deliveries": deliveries,
            "total_hours": round(sum(gift.production_time() for gift in all_gifts), 2),
            "total_price": round(sum(gift.price for gift in all_gifts), 2),
            "gift_count": total,
            "by_category": by_category,
            "category_bars": category_bars,
        }

    # ---------- Вътрешни помощни методи ----------
    @staticmethod
    def __next_id(items):
        return max((item.id for item in items), default=0) + 1

    def __save(self):
        self.__storage.save(self._children, self._gifts)
