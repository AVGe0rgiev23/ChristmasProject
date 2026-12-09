"""Дете: възраст, поведение (точки) и желания за писмото до Дядо Коледа."""


class Child:
    """Дете с валидирани данни. Точките за поведение се менят само чрез методи."""

    MAX_WISHES = 3

    def __init__(self, child_id, name, age, city, behavior=0):
        self.id = child_id
        self.name = name              # минава през setter-а
        self.age = age                # минава през setter-а (1-14)
        self.city = city              # минава през setter-а
        self.__behavior = behavior    # частен атрибут
        self.__wishes = []            # частен атрибут

    # ---------- Име ----------
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = "" if value is None else str(value).strip()
        if not value:
            raise ValueError("Името не може да е празно.")
        self._name = value

    # ---------- Град ----------
    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        value = "" if value is None else str(value).strip()
        if not value:
            raise ValueError("Градът не може да е празен.")
        self._city = value

    # ---------- Възраст ----------
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Възрастта трябва да е цяло число.")
        if not 1 <= value <= 14:
            raise ValueError("Възрастта трябва да е между 1 и 14 години.")
        self._age = value

    # ---------- Поведение: само за четене (няма setter) ----------
    @property
    def behavior(self):
        return self.__behavior

    @property
    def is_nice(self):
        return self.__behavior >= 0

    @property
    def mood_percent(self):
        """Точките за поведение като процент 0-100 за скалата на страницата (50% = граница добро/лошо)."""
        return max(0, min(100, 50 + self.__behavior * 5))

    def add_good_deed(self):
        self.__behavior += 1

    def add_bad_deed(self):
        self.__behavior -= 1

    # ---------- Желания ----------
    def add_wish(self, gift):
        if len(self.__wishes) >= Child.MAX_WISHES:
            raise ValueError("Не може повече от 3 желания!")
        if gift in self.__wishes:                      # работи през Gift.__eq__
            raise ValueError(f"{gift.name} вече е в писмото.")
        if not gift.is_suitable_for(self.age):         # полиморфизъм, без type()
            raise ValueError(f"{gift.name} не е подходящ за възраст {self.age} г.")
        self.__wishes.append(gift)

    @property
    def free_slots(self):
        """Колко места за желания са останали свободни (от най-много 3)."""
        return Child.MAX_WISHES - len(self.__wishes)

    def set_wishes(self, gifts):
        """Заменя всички желания наведнъж. При грешка старите желания остават."""
        old_wishes = self.__wishes
        self.__wishes = []
        try:
            for gift in gifts:
                self.add_wish(gift)
        except ValueError:
            self.__wishes = old_wishes
            raise

    @property
    def wishes(self):
        return list(self.__wishes)                     # копие, не оригиналът

    def to_dict(self):
        """Речник за JSON. Желанията се пазят само като id-та на подаръците."""
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "city": self.city,
            "behavior": self.behavior,
            "wishes": [gift.id for gift in self.__wishes],
        }

    @classmethod
    def from_dict(cls, data, gifts_by_id):
        """Създава дете от речник. Желанията се свързват отново с обектите от каталога."""
        child = cls(data["id"], data["name"], data["age"], data["city"],
                    data.get("behavior", 0))
        for gift_id in data.get("wishes", []):
            gift = gifts_by_id.get(gift_id)
            if gift is None:
                continue                  # подаръкът вече не е в каталога - пропускаме го
            try:
                child.add_wish(gift)
            except ValueError:
                continue                  # неподходящо или повече от 3 - пропускаме
        return child
