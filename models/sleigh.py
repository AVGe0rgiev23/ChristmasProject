"""Шейната на Дядо Коледа: побира подаръци до максимално тегло."""


class Sleigh:
    """Шейна с ограничен товар. Не знае какви са подаръците - вика само weight()."""

    def __init__(self, max_kg):
        self.max_kg = max_kg                 # минава през setter-а
        self.__gifts = []                    # частен атрибут

    @property
    def max_kg(self):
        return self._max_kg

    @max_kg.setter
    def max_kg(self, value):
        try:
            value = float(value)
        except (TypeError, ValueError):
            raise ValueError("Товароносимостта трябва да е число.")
        if value <= 0:
            raise ValueError("Товароносимостта трябва да е по-голяма от 0.")
        self._max_kg = value

    @property
    def gifts(self):
        return list(self.__gifts)            # копие

    @property
    def load_kg(self):
        return round(sum(gift.weight() for gift in self.__gifts), 3)

    @property
    def free_kg(self):
        return round(self.max_kg - self.load_kg, 3)

    @property
    def percent_full(self):
        return min(100, round(self.load_kg * 100 / self.max_kg))

    def load(self, gift):
        """Товари подарък. Ако не се побира, хвърля ValueError и товарът не се променя."""
        weight = gift.weight()               # полиморфизъм: всеки вид подарък има свое тегло
        if round(self.load_kg + weight, 6) > self.max_kg:
            raise ValueError(f"{gift.name} ({weight:.2f} кг) не се побира в шейната – "
                             f"свободни са {self.free_kg:.2f} кг.")
        self.__gifts.append(gift)
