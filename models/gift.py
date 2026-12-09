"""Подаръци: абстрактният клас Gift и неговите наследници."""
from abc import ABC, abstractmethod


class Gift(ABC):
    """Абстрактен подарък. Не може да се създаде обект директно от него."""

    # Допълнителните полета на вида: {име на атрибута: етикет във формата}.
    # Така формата за нов подарък се строи без да знае кои видове съществуват.
    EXTRA_FIELDS = {}

    def __init__(self, gift_id, name, price):
        self.id = gift_id
        self.name = name      # минава през setter-а на name
        self.price = price    # минава през setter-а на price

    # ---------- Енкапсулация: име (защитен атрибут + property) ----------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = "" if value is None else str(value).strip()
        if not value:
            raise ValueError("Името на подаръка не може да е празно.")
        self._name = value

    # ---------- Енкапсулация: цена (частен атрибут + property) ----------
    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Цената трябва да е число.")
        if value < 0:
            raise ValueError("Цената не може да бъде отрицателна.")
        self.__price = value

    # ---------- Абстракция: всеки вид подарък трябва да ги реализира ----------
    @abstractmethod
    def category(self):
        """Връща вида на подаръка като текст."""

    @abstractmethod
    def production_time(self):
        """Колко часа е нужно на елфите да го изработят."""

    @abstractmethod
    def weight(self):
        """Тегло на подаръка в килограми (за шейната)."""

    # ---------- Общо поведение за всички подаръци ----------
    def is_suitable_for(self, age):
        """Подходящ ли е подаръкът за дете на тази възраст (по подразбиране - да)."""
        return True

    def describe(self):
        return f"{self.name} ({self.category()}) – {self.production_time()} ч."

    def to_dict(self):
        """Речник за запис в JSON. Наследниците добавят свои полета през super()."""
        return {
            "id": self.id,
            "type": self.category(),
            "name": self.name,
            "price": self.price,
        }

    @classmethod
    def from_dict(cls, data):
        """Обратното на to_dict(): създава подарък от речник (при зареждане от JSON)."""
        fields = {key: value for key, value in data.items() if key != "type"}
        fields["gift_id"] = fields.pop("id")
        return cls(**fields)

    # ---------- Предефинирани специални методи ----------
    def __str__(self):
        return self.describe()

    def __eq__(self, other):
        if not isinstance(other, Gift):
            return NotImplemented
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __lt__(self, other):
        """Сравняване по цена - позволява sorted(gifts)."""
        if not isinstance(other, Gift):
            return NotImplemented
        return self.price < other.price


class Toy(Gift):
    """Играчка - има минимална възраст."""

    EXTRA_FIELDS = {"min_age": "Минимална възраст (години)"}

    def __init__(self, gift_id, name, price, min_age):
        super().__init__(gift_id, name, price)
        self.min_age = min_age

    @property
    def min_age(self):
        return self._min_age

    @min_age.setter
    def min_age(self, value):
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Минималната възраст трябва да е цяло число.")
        if not 0 <= value <= 14:
            raise ValueError("Минималната възраст трябва да е между 0 и 14 години.")
        self._min_age = value

    def category(self):
        return "Играчка"

    def production_time(self):
        return 3

    def weight(self):
        return 1.0

    def is_suitable_for(self, age):
        # Полиморфизъм: само играчката знае за минималната възраст
        return age >= self.min_age

    def to_dict(self):
        data = super().to_dict()      # общите полета от Gift
        data["min_age"] = self.min_age
        return data


class Book(Gift):
    """Книга - времето за изработка зависи от броя страници."""

    EXTRA_FIELDS = {"pages": "Брой страници"}

    def __init__(self, gift_id, name, price, pages):
        super().__init__(gift_id, name, price)
        self.pages = pages

    @property
    def pages(self):
        return self._pages

    @pages.setter
    def pages(self, value):
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Страниците трябва да са цяло число.")
        if value < 1:
            raise ValueError("Книгата трябва да има поне 1 страница.")
        self._pages = value

    def category(self):
        return "Книга"

    def production_time(self):
        return 1 + self.pages // 100

    def weight(self):
        return 0.2 + self.pages * 0.001        # корици + хартия

    def to_dict(self):
        data = super().to_dict()
        data["pages"] = self.pages
        return data


class Sweet(Gift):
    """Сладкиш - тегло в грамове."""

    EXTRA_FIELDS = {"weight_g": "Тегло (грамове)"}

    def __init__(self, gift_id, name, price, weight_g):
        super().__init__(gift_id, name, price)
        self.weight_g = weight_g

    @property
    def weight_g(self):
        return self._weight_g

    @weight_g.setter
    def weight_g(self, value):
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Теглото трябва да е число.")
        if value <= 0:
            raise ValueError("Теглото трябва да е по-голямо от 0.")
        self._weight_g = value

    def category(self):
        return "Сладкиш"

    def production_time(self):
        return 0.5

    def weight(self):
        return self.weight_g / 1000            # грамове -> килограми

    def to_dict(self):
        data = super().to_dict()
        data["weight_g"] = self.weight_g
        return data


class Coal(Gift):
    """Въглен - подаръкът за лошите деца. Цената е 0."""

    def __init__(self):
        super().__init__(0, "Въглен", 0)

    def category(self):
        return "Въглен"

    def production_time(self):
        return 0.1

    def weight(self):
        return 0.5
