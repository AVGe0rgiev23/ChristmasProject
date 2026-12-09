"""Пакетът models. Тук се създава ЕДИНСТВЕНИЯТ обект workshop на цялото приложение."""
import os

from models.storage import JsonStorage
from models.workshop import Workshop

_PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(_PROJECT_DIR, "data", "workshop.json")

workshop = Workshop(JsonStorage(DATA_PATH))
