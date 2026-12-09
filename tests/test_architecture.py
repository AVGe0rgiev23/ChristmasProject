"""Архитектурни тестове: проверяват правилата от заданието директно в кода.

Ако някой наруши правило (например импортира flask в модел, сметне нещо в шаблон
или провери типа на подарък с type()), съответният тест пада.
"""
import ast
import json
import re
import unittest
from pathlib import Path

from models.child import Child
from models.gift import Gift, Toy, Book, Sweet, Coal

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".venv", "venv", ".git", "__pycache__", ".idea", "docs"}


def project_files(pattern, *folders):
    """Файловете от проекта (без venv, .git и т.н.), по шаблон."""
    folders = folders or (".",)
    found = []
    for folder in folders:
        for path in sorted((ROOT / folder).rglob(pattern)):
            relative = path.relative_to(ROOT)
            if not SKIP_DIRS.intersection(relative.parts[:-1]):
                found.append(path)
    return found


def parse(path):
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def app_code():
    """Кодът на приложението: models/, controllers/ и app.py."""
    return project_files("*.py", "models", "controllers") + [ROOT / "app.py"]


def call_name(node):
    """Име на извиквана функция или метод: type(...) -> "type", gift.weight() -> "weight"."""
    if isinstance(node.func, ast.Name):
        return node.func.id
    if isinstance(node.func, ast.Attribute):
        return node.func.attr
    return None


class ModelRulesTests(unittest.TestCase):
    """Моделът не знае нищо за Flask, HTML и заявки."""

    def test_models_do_not_import_flask(self):
        for path in project_files("*.py", "models"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    modules = [node.module or ""]
                else:
                    continue
                for module in modules:
                    with self.subTest(file=path.name, module=module):
                        self.assertFalse(module.split(".")[0] in ("flask", "werkzeug", "jinja2"),
                                         f"{path.name} импортира {module}")

    def test_models_contain_no_html(self):
        tags = "html|head|body|div|span|p|a|ul|ol|li|table|tr|td|h[1-6]|br|form|input|button"
        html = re.compile(rf"</?\s*({tags})\b", re.IGNORECASE)
        for path in project_files("*.py", "models"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    with self.subTest(file=path.name, text=node.value[:30]):
                        self.assertIsNone(html.search(node.value), f"HTML в {path.name}")


class PolymorphismRulesTests(unittest.TestCase):
    """Без if type(gift) == Toy: различията се решават с полиморфизъм."""

    CONCRETE_GIFTS = {"Toy", "Book", "Sweet", "Coal", "Puzzle"}

    def test_no_type_checks_in_the_application(self):
        for path in app_code():
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Call) and call_name(node) == "type":
                    self.fail(f"{path.name}, ред {node.lineno}: използва се type()")

    def test_no_isinstance_against_a_concrete_gift_class(self):
        for path in app_code():
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Call) and call_name(node) == "isinstance":
                    names = {n.id for n in ast.walk(node.args[1]) if isinstance(n, ast.Name)}
                    with self.subTest(file=path.name, line=node.lineno):
                        self.assertFalse(names & self.CONCRETE_GIFTS,
                                         f"{path.name}, ред {node.lineno}: isinstance към вид")

    def test_no_hasattr_probing_in_the_application(self):
        for path in app_code():
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Call) and call_name(node) in ("hasattr", "getattr"):
                    self.fail(f"{path.name}, ред {node.lineno}: {call_name(node)}()")

    def test_templates_do_not_branch_on_the_gift_kind(self):
        for path in project_files("*.html", "templates"):
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=path.name):
                self.assertIsNone(re.search(r"category\(\)\s*(==|!=)", text),
                                  f"{path.name} сравнява category()")

    def test_polymorphic_calls_are_used_in_at_least_two_places(self):
        names = {"category", "production_time", "weight", "is_suitable_for"}
        places = 0
        for path in project_files("*.py", "models"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Call) and call_name(node) in names:
                    places += 1
        self.assertGreaterEqual(places, 2)


class ControllerRulesTests(unittest.TestCase):
    """Контролерите само приемат заявката, викат модела и избират шаблон."""

    def test_controllers_have_no_loops_or_arithmetic(self):
        forbidden = (ast.For, ast.While, ast.ListComp, ast.SetComp, ast.DictComp,
                     ast.GeneratorExp, ast.BinOp)
        for path in project_files("*.py", "controllers"):
            for node in ast.walk(parse(path)):
                with self.subTest(file=path.name, line=getattr(node, "lineno", 0)):
                    self.assertNotIsInstance(node, forbidden,
                                             f"{path.name}: логика в контролер")

    def test_controllers_only_use_the_workshop_from_models(self):
        for path in project_files("*.py", "controllers"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("models"):
                    with self.subTest(file=path.name):
                        self.assertEqual(node.module, "models")
                        self.assertEqual([alias.name for alias in node.names], ["workshop"])

    def test_controllers_do_not_touch_files(self):
        for path in project_files("*.py", "controllers"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Call) and call_name(node) == "open":
                    self.fail(f"{path.name}: контролерът чете или пише файл")
                if isinstance(node, ast.Import):
                    self.assertNotIn("json", [alias.name for alias in node.names])


class TemplateRulesTests(unittest.TestCase):
    """Шаблоните само показват данни: без изчисления, без външни връзки."""

    EXPRESSION = re.compile(r"\{\{(.*?)\}\}|\{%(.*?)%\}", re.DOTALL)
    STRING = re.compile(r"\"[^\"]*\"|'[^']*'")
    ARITHMETIC = re.compile(r"\s[-+]\s|\*|/|%")

    def templates(self):
        return project_files("*.html", "templates")

    def test_templates_do_no_arithmetic(self):
        for path in self.templates():
            text = re.sub(r"\{#.*?#\}", "", path.read_text(encoding="utf-8"), flags=re.DOTALL)
            for match in self.EXPRESSION.finditer(text):
                expression = self.STRING.sub("''", match.group(1) or match.group(2))
                with self.subTest(file=path.name, expression=expression.strip()):
                    self.assertIsNone(self.ARITHMETIC.search(expression),
                                      f"{path.name}: изчисление в шаблон: {expression.strip()}")

    def test_no_external_urls_anywhere(self):
        files = self.templates() + project_files("*.css", "static")
        for path in files:
            text = path.read_text(encoding="utf-8").replace("http://www.w3.org/2000/svg", "")
            with self.subTest(file=path.name):
                self.assertIsNone(re.search(r"https?://|@import|//cdn", text),
                                  f"{path.name} сочи към външен ресурс")

    def test_all_css_lives_in_style_css(self):
        for path in self.templates():
            text = path.read_text(encoding="utf-8")
            with self.subTest(file=path.name):
                self.assertIsNone(re.search(r"<style|\sstyle\s*=", text),
                                  f"{path.name}: вграден CSS")

    def test_no_javascript(self):
        for path in self.templates():
            with self.subTest(file=path.name):
                self.assertNotIn("<script", path.read_text(encoding="utf-8").lower())

    def test_every_page_extends_the_base_template(self):
        for path in self.templates():
            if path.name == "base.html":
                continue
            with self.subTest(file=path.name):
                self.assertIn('{% extends "base.html" %}', path.read_text(encoding="utf-8"))

    def test_base_links_the_stylesheet_with_url_for(self):
        base = (ROOT / "templates" / "base.html").read_text(encoding="utf-8")
        self.assertIn("url_for('static', filename='style.css')", base)


class NoDatabaseTests(unittest.TestCase):
    """Данните са в JSON файл: без база данни и ORM."""

    def test_no_database_files(self):
        for pattern in ("*.db", "*.sqlite", "*.sqlite3"):
            self.assertEqual(project_files(pattern), [], f"намерен файл {pattern}")

    def test_no_database_libraries_imported(self):
        banned = {"sqlite3", "sqlalchemy", "flask_sqlalchemy", "peewee", "pymongo",
                  "mysql", "psycopg2"}
        for path in project_files("*.py"):
            for node in ast.walk(parse(path)):
                if isinstance(node, ast.Import):
                    modules = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    modules = [node.module or ""]
                else:
                    continue
                with self.subTest(file=path.name):
                    self.assertFalse(banned & {module.split(".")[0] for module in modules})

    def test_requirements_only_ask_for_flask(self):
        text = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        lines = [line.strip().lower() for line in text.splitlines() if line.strip()]
        self.assertTrue(lines and all(line.startswith("flask") for line in lines), lines)

    def test_demo_data_is_valid_json(self):
        data = json.loads((ROOT / "data" / "workshop.json").read_text(encoding="utf-8"))
        self.assertIn("children", data)
        self.assertIn("gifts", data)


class OopChecklistTests(unittest.TestCase):
    """Минималните изисквания към ООП от точка 5 на заданието."""

    def test_abstract_class_with_at_least_two_abstract_methods(self):
        self.assertGreaterEqual(len(Gift.__abstractmethods__), 2)
        with self.assertRaises(TypeError):
            Gift(1, "Нещо", 5)

    def test_at_least_four_subclasses_implement_the_abstract_methods(self):
        concrete = [cls for cls in Gift.__subclasses__() if not cls.__abstractmethods__]
        self.assertTrue({Toy, Book, Sweet, Coal} <= set(concrete))

    def test_super_is_used_in_constructors_and_in_another_method(self):
        tree = parse(ROOT / "models" / "gift.py")
        constructors, other_methods = 0, 0
        for cls in [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name != "Gift"]:
            for method in [n for n in cls.body if isinstance(n, ast.FunctionDef)]:
                uses_super = any(isinstance(n, ast.Call) and call_name(n) in ("__init__", "to_dict")
                                 and isinstance(n.func, ast.Attribute)
                                 and isinstance(n.func.value, ast.Call)
                                 and call_name(n.func.value) == "super"
                                 for n in ast.walk(method))
                if uses_super and method.name == "__init__":
                    constructors += 1
                elif uses_super:
                    other_methods += 1
        self.assertGreaterEqual(constructors, 3)       # Toy, Book, Sweet (+ Coal)
        self.assertGreaterEqual(other_methods, 1)      # to_dict()

    def test_at_least_three_private_attributes(self):
        names = set()
        for obj in (Toy(1, "А", 1, 3), Child(1, "Б", 5, "София")):
            names |= {key for key in vars(obj) if re.match(r"^_[A-Za-z]+__\w+", key)}
        self.assertGreaterEqual(len(names), 3, names)

    def test_at_least_two_validating_setters_raise_value_error(self):
        setters = 0
        for path in project_files("*.py", "models"):
            for node in ast.walk(parse(path)):
                is_setter = isinstance(node, ast.FunctionDef) and any(
                    isinstance(d, ast.Attribute) and d.attr == "setter"
                    for d in node.decorator_list)
                if is_setter and any(isinstance(n, ast.Raise) for n in ast.walk(node)):
                    setters += 1
        self.assertGreaterEqual(setters, 2)

    def test_a_special_method_is_overridden(self):
        for special in ("__str__", "__eq__", "__lt__"):
            self.assertIn(special, Gift.__dict__)

    def test_behavior_and_wishes_are_not_changeable_directly(self):
        child = Child(1, "Мария", 7, "София")
        with self.assertRaises(AttributeError):
            child.behavior = 10
        child.wishes.append(Coal())
        self.assertEqual(child.wishes, [])


if __name__ == "__main__":
    unittest.main()
