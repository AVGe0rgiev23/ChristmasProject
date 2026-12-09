"""Демо за защитата: нов вид подарък БЕЗ промяна във Workshop.

Този файл НЕ е част от приложението. Тестът tests/test_puzzle_demo.py го зарежда и доказва,
че работи. На защитата направи следното (отнема 1 минута):

1. Копирай класа Puzzle от този файл в края на models/gift.py.
2. В models/storage.py добави Puzzle към импорта и един ред в регистъра:
       GIFT_TYPES = {..., "Пъзел": Puzzle}
3. Рестартирай приложението. Вече "Пъзел" се появява във формата за нов подарък, в каталога,
   в писмото, в отчета (по вид), в шейната и при елфите - а models/workshop.py е непроменен.
"""
from models.gift import Gift


class Puzzle(Gift):
    """Пъзел - има брой части."""

    EXTRA_FIELDS = {"pieces": "Брой части"}

    def __init__(self, gift_id, name, price, pieces):
        super().__init__(gift_id, name, price)
        self.pieces = pieces

    @property
    def pieces(self):
        return self._pieces

    @pieces.setter
    def pieces(self, value):
        try:
            value = int(value)
        except (TypeError, ValueError):
            raise ValueError("Частите трябва да са цяло число.")
        if value < 1:
            raise ValueError("Пъзелът трябва да има поне 1 част.")
        self._pieces = value

    def category(self):
        return "Пъзел"

    def production_time(self):
        return 1 + self.pieces // 500

    def weight(self):
        return 0.1 + self.pieces * 0.0004

    def to_dict(self):
        data = super().to_dict()
        data["pieces"] = self.pieces
        return data
