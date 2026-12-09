"""Елфи със специалност: всеки изработва определен вид подаръци."""


class Elf:
    """Елф. Специалност None означава помощник, който може да прави всичко."""

    def __init__(self, name, specialty=None):
        self.name = name                     # минава през setter-а
        self.specialty = specialty
        self.__assigned = []                 # частен атрибут

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = "" if value is None else str(value).strip()
        if not value:
            raise ValueError("Името на елфа не може да е празно.")
        self._name = value

    def can_make(self, gift):
        """Може ли елфът да изработи този подарък (според вида му от category())."""
        return self.specialty is None or gift.category() == self.specialty

    def assign(self, gift):
        if not self.can_make(gift):
            raise ValueError(f"{self.name} прави само „{self.specialty}“.")
        self.__assigned.append(gift)

    @property
    def assigned(self):
        return list(self.__assigned)

    @property
    def hours(self):
        """Общо часове работа на елфа - сбор от production_time() на подаръците му."""
        return round(sum(gift.production_time() for gift in self.__assigned), 2)

    def __str__(self):
        return f"{self.name} ({self.specialty or 'помощник'})"
