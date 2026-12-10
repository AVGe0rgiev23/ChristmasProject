# 🎅 Работилницата на Дядо Коледа – пълно обяснение за защита

> Този документ обяснява **всичко** в проекта: какво прави, как е подреден, всеки клас и метод,
> четирите принципа на ООП (OOP) с точни места в кода, как частите са свързани и как работят
> заедно. Написан е на български с английски термини.
>
> **Как да го четеш:** започни от раздел 1 и 2 (общата картина), после 4 (ООП – най-важното за
> защитата), после 5–8 (детайли), а раздел 14–16 е за репетиция преди изпита.

---

## Съдържание

1. [Какво прави приложението](#1-какво-прави-приложението)
2. [Технологии и структура на файловете](#2-технологии-и-структура-на-файловете)
3. [Архитектура MVC и как тече една заявка](#3-архитектура-mvc-и-как-тече-една-заявка)
4. [Четирите принципа на ООП](#4-четирите-принципа-на-ооп)
5. [Клас по клас (Models)](#5-клас-по-клас-models)
6. [Контролерите (Controllers)](#6-контролерите-controllers)
7. [Шаблоните (Views)](#7-шаблоните-views)
8. [Съхранение на данните (JSON)](#8-съхранение-на-данните-json)
9. [Как са свързани класовете (диаграми)](#9-как-са-свързани-класовете)
10. [Пълни сценарии стъпка по стъпка](#10-пълни-сценарии-стъпка-по-стъпка)
11. [Design patterns в проекта](#11-design-patterns-в-проекта)
12. [Тестовете и защо са интересни](#12-тестовете)
13. [Демото „Puzzle“ за защитата](#13-демото-puzzle-за-защитата)
14. [Речник на термините](#14-речник-на-термините)
15. [Въпроси от комисията и отговори](#15-въпроси-от-комисията-и-отговори)
16. [Слаби места (бъди честен/честна)](#16-слаби-места-и-как-да-ги-обясниш)

---

## 1. Какво прави приложението

Уеб приложение (Flask), което симулира работилницата на Дядо Коледа:

| Функция | Какво се случва |
|---|---|
| **Деца** | Добавяш деца (име, възраст 1–14, град). Всяко има точки за поведение. |
| **Дела** | Записваш добро дело (+1) или лошо дело (−1) за дете. |
| **Каталог с подаръци** | Има три вида подаръци: играчки, книги, сладкиши. Можеш да добавяш нови, да филтрираш по вид и да сортираш по цена. |
| **Писмо до Дядо Коледа** | Всяко дете избира до **3** желания. Играчките имат минимална възраст – неподходящите се блокират. |
| **Правило за подаръците** | Добро дете (точки ≥ 0) получава желанията си. Лошо дете (точки < 0) получава **въглен** (`Coal`). |
| **Маршрут на шейната** | Децата са групирани по град (всеки град е спирка). |
| **Отчет** | Колко часа работа, обща цена, брой подаръци, разпределение по вид, колко се побира в шейната и какво е натоварването на всеки елф. |
| **Начало** | Показва колко дни остават до Коледа. |

Данните се пазят в един JSON файл (`data/workshop.json`) – **няма база данни**.

---

## 2. Технологии и структура на файловете

**Технологии:** Python 3.10+, Flask 3 (уеб рамка), Jinja2 (шаблони – идва с Flask), чист CSS
(без Bootstrap, без CDN), JSON за данни, `unittest` за тестове, `flake8` за стил.
`requirements.txt` съдържа само Flask.

```
ChristmasProject/
├── app.py                       ← входна точка: create_app(), регистрира Blueprint-ите
├── requirements.txt             ← само Flask
├── .flake8                      ← правила за стил (макс. 100 символа на ред)
│
├── models/                      ← MODEL: данните и бизнес правилата (чист Python, без Flask)
│   ├── __init__.py              ← създава ЕДИНСТВЕНИЯ обект `workshop`
│   ├── gift.py                  ← Gift (абстрактен) + Toy, Book, Sweet, Coal
│   ├── child.py                 ← Child
│   ├── elf.py                   ← Elf
│   ├── sleigh.py                ← Sleigh
│   ├── storage.py               ← JsonStorage + регистър GIFT_TYPES
│   └── workshop.py              ← Workshop (фасада/„мозъкът“)
│
├── controllers/                 ← CONTROLLER: приемат заявки, викат модела, избират шаблон
│   ├── main_controller.py       ← /, /report, /route
│   ├── gift_controller.py       ← /gifts/, /gifts/new
│   └── child_controller.py      ← /children/, /new, /<id>, /<id>/deed, /<id>/letter
│
├── templates/                   ← VIEW: Jinja2 HTML шаблони
│   ├── base.html                ← обща рамка (меню, flash съобщения, footer)
│   ├── index.html, report.html, route.html, 404.html
│   ├── children/ (list, detail, new, letter).html
│   └── gifts/ (list, new).html
│
├── static/style.css             ← целият CSS (723 реда)
├── data/workshop.json           ← „базата данни“
├── tests/                       ← 162 теста
└── docs/                        ← планове, снимки, puzzle_demo.py (демо за защитата)
```

**Зависимости между файловете (кой кого импортира):**

```
app.py ──► controllers/*.py ──► models/__init__.py (workshop)
                                   │
                                   ├──► models/workshop.py ──► child, elf, gift (Coal), sleigh, storage
                                   └──► models/storage.py  ──► child, gift (Toy, Book, Sweet)
models/child.py   ──► (нищо от проекта; приема Gift обекти отвън)
models/gift.py    ──► (нищо от проекта)
models/elf.py     ──► (нищо)
models/sleigh.py  ──► (нищо)
```

Обърни внимание: `gift.py`, `child.py`, `elf.py`, `sleigh.py` **не импортират нищо** от проекта.
Те са „листата“ – чисти класове. Колкото по-нагоре в списъка, толкова повече знаят за другите.

---

## 3. Архитектура MVC и как тече една заявка

**MVC = Model – View – Controller.** Идеята е да разделиш отговорностите:

| Част | Отговорност | Къде е | Какво НЕ трябва да прави |
|---|---|---|---|
| **Model** | Данни + правила (валидация, изчисления) | `models/` | Да знае за Flask, HTML, заявки |
| **View** | Показване на данни | `templates/` | Да смята или взема решения за бизнес логика |
| **Controller** | „Диригент“: приема заявка → вика модела → връща страница | `controllers/` | Да има цикли, изчисления, да чете файлове |

> Тези правила не са само добри намерения – **тестовете ги налагат автоматично**
> (`tests/test_architecture.py`, вж. раздел 12).

### Как минава една заявка (пример: потребителят отваря `/gifts/?category=Книга&sort=price`)

```
1. Браузърът праща GET /gifts/?category=Книга&sort=price
2. Flask търси route, който съвпада → gift_controller.list_gifts()
3. Контролерът чете параметрите: category="Книга", sort="price"
4. Вика workshop.filter_gifts("Книга", "price")           ← моделът върши работата
5. Workshop взима копие на списъка с подаръци, филтрира по gift.category(),
   сортира с sorted(gifts) (което ползва Gift.__lt__ → по цена)
6. Контролерът вика render_template("gifts/list.html", gifts=..., ...)
7. Jinja2 слага данните в HTML-а (разширява base.html)
8. Браузърът получава готовата страница
```

### Как се създава приложението (`app.py`)

```python
def create_app():
    app = Flask(__name__)
    app.secret_key = "ho-ho-ho"          # нужен за flash() съобщенията (ползват session)
    app.register_blueprint(main_bp)      # закача маршрутите от main_controller
    app.register_blueprint(gifts_bp)     # ... от gift_controller
    app.register_blueprint(children_bp)  # ... от child_controller
    @app.errorhandler(404) ...           # показва 404.html при несъществуваща страница
    return app
```

- **Application factory** (`create_app`): функция, която създава приложението. Удобно е за тестове – всеки тест може да получи свежо приложение.
- **Blueprint**: „пакет от маршрути“. Всеки контролер е Blueprint с `url_prefix`
  (`/gifts`, `/children`). Главният няма префикс.
- `create_app().run(debug=True)` – стартира сървъра само ако пуснеш `python app.py`.

---

## 4. Четирите принципа на ООП

**ООП (OOP – Object-Oriented Programming)** е стил на програмиране, при който програмата е
построена от **обекти** (objects) – съчетание от данни (атрибути) и поведение (методи).
**Клас (class)** е „чертежът“, **обект (object/instance)** е конкретното нещо по този чертеж.
Пример: `Toy` е клас; „Плюшено мече“ е обект от клас `Toy`.

Четирите принципа са: **Encapsulation, Inheritance, Polymorphism, Abstraction**.

---

### 🔒 4.1 Encapsulation (Капсулиране)

**Какво означава:** данните и методите, които работят с тях, са събрани в един клас, а
**вътрешността е скрита**. Отвън се влиза само през контролирани „врати“ (методи/properties).
Така обектът **сам пази валидността си** – никой не може да му сложи „невъзможна“ стойност.

**Аналогия:** банкомат. Не бръкваш в сейфа; натискаш бутони и банкоматът проверява
дали можеш да вземеш парите.

**Какви инструменти има Python за това:**

| Запис | Значение |
|---|---|
| `self.name` | публичен – всеки го ползва |
| `self._name` | **protected** (по конвенция): „не пипай отвън“ – Python не пречи |
| `self.__price` | **private**: Python преименува на `_Gift__price` (**name mangling**), така че `gift.__price` отвън дава грешка |
| `@property` | позволява метод да се вика като атрибут (`child.age`, без скоби) |
| `@x.setter` | кода, който се изпълнява при `child.age = 5` – тук се прави валидацията |

#### Всички места, където има Encapsulation

**1) Setter-и с валидация** (всеки хвърля `ValueError` при лоша стойност):

| Клас | Property | Правило |
|---|---|---|
| `Child` | `name` | не може да е празно (след `strip()`) |
| `Child` | `city` | не може да е празно |
| `Child` | `age` | цяло число от 1 до 14 |
| `Gift` | `name` | не може да е празно |
| `Gift` | `price` | число ≥ 0 |
| `Toy` | `min_age` | цяло число 0–14 |
| `Book` | `pages` | цяло число ≥ 1 |
| `Sweet` | `weight_g` | число > 0 |
| `Elf` | `name` | не може да е празно |
| `Sleigh` | `max_kg` | число > 0 |

Ключов трик: **конструкторът също минава през setter-а.** В `Child.__init__` пише
`self.age = age` (не `self._age = age`). Затова дори при създаване на обект
`Child(1, "Мария", 99, "София")` ще получиш `ValueError`. Няма начин да създадеш „счупено“ дете.

**2) Private атрибути (`__`):**

| Атрибут | Клас | Защо е скрит |
|---|---|---|
| `__behavior` | `Child` | точките да се променят само с `add_good_deed()` / `add_bad_deed()` (±1) |
| `__wishes` | `Child` | желанията да минават през `add_wish()` – проверява лимит 3, дубликати, възраст |
| `__price` | `Gift` | цената да минава през setter-а |
| `__assigned` | `Elf` | подаръците се добавят само с `assign()` (проверява специалността) |
| `__gifts` | `Sleigh` | товарът само през `load()` (проверява теглото) |
| `__storage`, `__sleigh_max_kg` | `Workshop` | вътрешни зависимости |
| `__path` | `JsonStorage` | пътят до файла е вътрешен |

**3) Property без setter = read-only.** `Child.behavior` има само getter. Затова
`child.behavior = 100` дава `AttributeError`. Единственият начин е `add_good_deed()`.
(Има тест: `test_behavior_and_wishes_are_not_changeable_directly`.)

**4) Връщане на копие, не на оригинала (defensive copy):**

```python
@property
def wishes(self):
    return list(self.__wishes)      # нов списък!
```

Ако върнеше самия `self.__wishes`, някой би могъл да направи `child.wishes.append(...)`
и да прескочи проверките (лимит 3, възраст). Така `child.wishes.append(x)` променя
само копието. Същото правят `Sleigh.gifts`, `Elf.assigned`, `Workshop.children`, `Workshop.gifts`.

**5) Всичко-или-нищо при промяна (`Child.set_wishes`):** запазва старите желания, опитва
да добави новите и ако нещо не е наред, **връща старите** и повдига грешка. Обектът
никога не остава наполовина променен.

**6) Изчисляеми properties:** `Child.is_nice`, `Child.mood_percent`, `Child.free_slots`,
`Elf.hours`, `Sleigh.load_kg/free_kg/percent_full` – изглеждат като атрибути, но се
смятат при всяко четене, така че не могат да се разсинхронизират.

---

### 🧬 4.2 Inheritance (Наследяване)

**Какво означава:** един клас (**child class / subclass / наследник**) може да „взима“
всичко от друг клас (**parent class / superclass / родител / базов клас**) и да добавя или
променя неща. Връзката е **„е един“ (is-a)**: Играчката *е* Подарък.

**Аналогия:** „Превозно средство“ е родител; „Кола“ и „Велосипед“ са деца. И двете имат
„скорост“, но всяка си има свои детайли.

**Единствената йерархия в проекта – при подаръците:**

```
                  Gift                      ← PARENT (абстрактен, ABC)
                    │                          id, name, price
                    │                          is_suitable_for(), describe(), to_dict()...
   ┌────────┬───────┴───────┬────────┐
  Toy      Book           Sweet     Coal    ← CHILDREN (наследници)
 min_age   pages         weight_g   (фиксиран: id=0, цена 0)
```

```python
class Toy(Gift):                              # Toy наследява Gift
    def __init__(self, gift_id, name, price, min_age):
        super().__init__(gift_id, name, price)   # ← вика конструктора на РОДИТЕЛЯ
        self.min_age = min_age                   # ← добавя СВОЕ поле
```

**Какво наследява всеки наследник безплатно от `Gift`:**

| Наследено | Описание |
|---|---|
| Атрибути `id`, `name`, `price` | заедно с валидацията им (setter-ите) |
| `is_suitable_for(age)` | по подразбиране `True` |
| `describe()` | „Име (Вид) – X ч.“ – вика абстрактните методи |
| `to_dict()` / `from_dict()` | превръщане към/от речник за JSON |
| `__str__`, `__eq__`, `__hash__`, `__lt__` | текст, сравнение, хеш |

**Какво добавя всеки наследник:**

| Клас | Собствено поле | Реализира (задължителни) | Предефинира (override) |
|---|---|---|---|
| `Toy` | `min_age` (с setter 0–14) | `category`, `production_time`, `weight` | `is_suitable_for`, `to_dict` |
| `Book` | `pages` (setter ≥ 1) | `category`, `production_time`, `weight` | `to_dict` |
| `Sweet` | `weight_g` (setter > 0) | `category`, `production_time`, `weight` | `to_dict` |
| `Coal` | – | `category`, `production_time`, `weight` | `__init__` (фиксира `0, "Въглен", 0`) |

**`super()`** – това е „обаждане към родителя“. Използва се на две места:
1. В конструкторите: `super().__init__(gift_id, name, price)` – родителят настройва общите полета.
2. В `to_dict()`: `data = super().to_dict()` взема общите полета (`id`, `type`, `name`, `price`),
   а наследникът дописва своето (`data["min_age"] = ...`).

Без `super()` щеше да се копира един и същ код в трите наследника (нарушава принципа DRY –
Don't Repeat Yourself).

**Има ли друго наследяване?** Не. `Child`, `Elf`, `Sleigh`, `Workshop`, `JsonStorage` са
самостоятелни класове (всички наследяват само `object`, което Python прави автоматично).
Единственото друго наследяване е `Gift(ABC)` – `ABC` е готов клас от Python, който позволява
абстрактни методи.

---

### 🎭 4.3 Polymorphism (Полиморфизъм)

**Какво означава:** „много форми“. Викаш **един и същ метод** върху различни обекти и
**всеки отговаря по свой начин**. Извикващият код **не знае и не го интересува** точния тип.

**Аналогия:** казваш на „животно“ да издаде звук – кучето лае, котката мяука. Не питаш
„ти куче ли си?“, просто викаш `make_sound()`.

#### Таблицата на полиморфизма

| Метод | `Toy` | `Book` | `Sweet` | `Coal` |
|---|---|---|---|---|
| `category()` | `"Играчка"` | `"Книга"` | `"Сладкиш"` | `"Въглен"` |
| `production_time()` | `3` | `1 + pages // 100` | `0.5` | `0.1` |
| `weight()` (кг) | `1.0` | `0.2 + pages * 0.001` | `weight_g / 1000` | `0.5` |
| `is_suitable_for(age)` | `age >= min_age` | `True` (от родителя) | `True` | `True` |

#### Къде **се ползва** полиморфизмът (най-важното!)

Във всички тези места кодът вика метод на `gift`, **без `if`/`isinstance`/`type`**:

| Къде | Код | Какво се случва |
|---|---|---|
| `Sleigh.load()` | `weight = gift.weight()` | Шейната не знае дали е книга или играчка – пита за теглото |
| `Sleigh.load_kg` | `sum(gift.weight() for ...)` | сбор на тегла от различни видове |
| `Elf.hours` | `sum(gift.production_time() ...)` | сбор на часове |
| `Elf.can_make()` | `gift.category() == self.specialty` | специалност vs. вид |
| `Child.add_wish()` | `gift.is_suitable_for(self.age)` | само `Toy` отказва по възраст |
| `Workshop.filter_gifts()` | `gift.category() == category` | филтър по вид |
| `Workshop.report()` | `gift.category()`, `gift.production_time()` | статистики |
| `Workshop.assign_to_elves()` | `gift.category()` | избор на елф |
| Шаблони | `gift.category()`, `gift.production_time()`, `gift.describe()`, `gift.is_suitable_for(...)` | показване |

> 💡 **Доказателство, че е „чист“ полиморфизъм:** `test_architecture.py` **забранява**
> `type()`, `isinstance(x, Toy)`, `hasattr()`, `getattr()` в кода на приложението и
> сравнения като `category() == "..."` в шаблоните. Ако някой ги добави – тестът пада.

#### Видове полиморфизъм в проекта

1. **Method overriding (предефиниране):** `Toy.is_suitable_for()` замества версията от
   `Gift`. `to_dict()` е предефиниран във всички наследници (и вика `super()`).
2. **Реализация на абстрактни методи:** `category`, `production_time`, `weight` – всеки
   клас дава своя версия.
3. **Operator overloading / magic (dunder) methods в `Gift`:**

| Метод | Какво позволява | Къде се ползва |
|---|---|---|
| `__str__` | `str(gift)` / `print(gift)` дава `describe()` | показване |
| `__eq__` | `gift1 == gift2` ако имат еднакво `id` | `if gift in self.__wishes` в `add_wish` – проверява за дубликат |
| `__hash__` | нужен, щом е предефиниран `__eq__` – без него обектът не може да е ключ в речник/множество | запазва се коректността |
| `__lt__` | `gift1 < gift2` сравнява по цена | `sorted(gifts)` в `filter_gifts` |

4. **Registry-базиран полиморфизъм** (вж. 11): `GIFT_TYPES[kind](...)` създава обект от
   правилния клас без `if kind == "Играчка"`.

#### Най-силният пример (кажи го на комисията)

`Workshop.report()` получава **смесен списък** от подаръци (играчки, книги, сладкиши, въглен)
и върши всичко с **един цикъл**, без да проверява типове. Ако добавиш пети вид (напр. `Puzzle`),
`report()` **не се променя** и пак работи. Това е [Open/Closed принципът](#11-design-patterns-в-проекта).

---

### 🧩 4.4 Abstraction (Абстракция)

**Какво означава:** показваш **„какво“ прави нещо**, а скриваш **„как“**. Потребителят на
класа ползва прост интерфейс и не се интересува от вътрешните детайли.

Има **две нива** на абстракция в проекта:

#### Ниво 1: Абстрактен клас (`abc` модул)

```python
class Gift(ABC):
    @abstractmethod
    def category(self): ...
    @abstractmethod
    def production_time(self): ...
    @abstractmethod
    def weight(self): ...
```

- `ABC` + `@abstractmethod` казва: „всеки подарък **трябва** да има вид, време за изработка
  и тегло, но **как** точно – решава всеки вид“.
- **Не може да се създаде обект от `Gift`:** `Gift(1, "x", 5)` → `TypeError`.
  (Има тест `test_abstract_class_with_at_least_two_abstract_methods`.) Логично – „подарък
  изобщо“ няма тегло; има конкретен подарък.
- Ако наследник **забрави** да реализира някой абстрактен метод, **и той** не може да се
  инстанцира → `TypeError` веднага (а не грешка по-късно при употреба).
- Абстрактният клас е **договор (contract/interface):** гарантира, че `Sleigh`, `Elf` и
  `Workshop` винаги могат да извикат `gift.weight()` и т.н.

**Разлика „абстракция vs. капсулиране“** (често питан въпрос):
- *Encapsulation* = **скриване на данни** + защита от неправилна промяна (private, setter).
- *Abstraction* = **скриване на сложност** зад прост интерфейс (абстрактен клас, фасада).

#### Ниво 2: Абстракция на слоеве (архитектурна)

| Абстракция | Какво крие | Какво вижда извикващият |
|---|---|---|
| `Workshop` | елфи, шейна, JSON, правила за желания, създаване на `Coal`… | `workshop.report()`, `add_child()`, `write_letter()` |
| `JsonStorage` | формат на файла, временен файл, `os.replace`, парсване | `save(children, gifts)` и `load()` |
| `Gift.EXTRA_FIELDS` | кои полета има всеки вид | формата за нов подарък се строи от речника, без да знае видовете |

Контролерите **не знаят**, че има JSON, елфи или шейна. Викат само методи на `Workshop`.
(Тест: `test_controllers_only_use_the_workshop_from_models` – контролерите могат да импортират
от `models` само `workshop`.)

---

### 📌 4.5 Обобщение: принцип → къде → защо

| Принцип | Основни места | Едно изречение |
|---|---|---|
| **Encapsulation** | `Child.__behavior`, `Child.__wishes`, `Gift.__price`, всички setter-и, `wishes` връща копие | Обектът сам пази валидността си; отвън не можеш да го счупиш |
| **Inheritance** | `Gift` → `Toy`, `Book`, `Sweet`, `Coal`; `super().__init__()`, `super().to_dict()` | Общият код е на едно място (в `Gift`), наследниците добавят само различията |
| **Polymorphism** | `weight()`, `production_time()`, `category()`, `is_suitable_for()`; `__eq__`, `__lt__`, `__str__` | Един вик – различно поведение, без `if type` |
| **Abstraction** | `Gift(ABC)` + `@abstractmethod`; `Workshop` като фасада; `JsonStorage` | Използваш „какво“, не „как“; не можеш да създадеш „подарък изобщо“ |

---

## 5. Клас по клас (Models)

### 5.1 `Gift` и наследниците (`models/gift.py`)

#### Клас `Gift(ABC)` – абстрактният родител

**Class атрибут:**
- `EXTRA_FIELDS = {}` – речник `{име_на_атрибут: етикет_във_формата}`. Всеки наследник го
  предефинира (напр. `Toy.EXTRA_FIELDS = {"min_age": "Минимална възраст (години)"}`).
  Използва се от формата за нов подарък и от `Workshop.add_gift()`.

**Конструктор:** `__init__(self, gift_id, name, price)` – слага `id`, а `name` и `price`
минават през setter-ите (валидация).

**Методи:**

| Метод | Вид | Какво прави |
|---|---|---|
| `name` (property+setter) | encapsulation | `_name`; не може да е празно, `strip()`-ва интервали |
| `price` (property+setter) | encapsulation | `__price`; превръща в `float`, не може да е < 0 |
| `category()` | `@abstractmethod` | връща вида като текст |
| `production_time()` | `@abstractmethod` | часове за изработка |
| `weight()` | `@abstractmethod` | килограми |
| `is_suitable_for(age)` | обикновен | по подразбиране `True`; `Toy` го предефинира |
| `describe()` | обикновен | `"Име (Вид) – X ч."` (вика абстрактните методи → полиморфизъм) |
| `to_dict()` | обикновен | `{"id", "type", "name", "price"}` – основа за JSON |
| `from_dict(data)` | `@classmethod` | създава обект от речник: маха `"type"`, преименува `"id"`→`"gift_id"`, вика `cls(**fields)` |
| `__str__` | dunder | `describe()` |
| `__eq__` | dunder | равни ако `id` е еднакво; `NotImplemented` ако `other` не е `Gift` |
| `__hash__` | dunder | `hash(self.id)` (задължително заедно с `__eq__`) |
| `__lt__` | dunder | по цена – за `sorted()` |

**Какво е `@classmethod` `from_dict`?** Метод, който получава **класа** (`cls`) вместо
обекта. Работи като алтернативен конструктор. Понеже е в `Gift`, но се вика като
`Toy.from_dict(...)`, `cls` е `Toy` и `cls(**fields)` създава `Toy`. Така **не се пише
отделен `from_dict` за всеки наследник** (наследяване + полиморфизъм на класово ниво).

**Защо `return NotImplemented`, а не `False`?** Това е правилният начин в Python да кажеш
„не знам как да сравня с този тип“ – Python тогава пробва другата страна, а накрая връща `False`.

#### `Toy` – Играчка
- Поле: `min_age` (0–14). `EXTRA_FIELDS = {"min_age": ...}`.
- `category()` → `"Играчка"`; `production_time()` → `3`; `weight()` → `1.0`.
- **`is_suitable_for(age)` → `age >= self.min_age`.** Единственият вид с ограничение по възраст.
- `to_dict()` → общите + `min_age`.

#### `Book` – Книга
- Поле: `pages` (≥ 1).
- `production_time()` → `1 + pages // 100` (`//` е целочислено деление: 250 стр. → 1+2 = 3 ч.;
  480 стр. → 1+4 = 5 ч.).
- `weight()` → `0.2 + pages * 0.001` (корици + хартия; 250 стр. = 0.45 кг).

#### `Sweet` – Сладкиш
- Поле: `weight_g` (грамове, > 0).
- `production_time()` → `0.5`; `weight()` → `weight_g / 1000` (грамове → кг).

#### `Coal` – Въглен
- Няма параметри: `__init__` вика `super().__init__(0, "Въглен", 0)`.
- `production_time()` → `0.1`; `weight()` → `0.5`.
- **Не е в `GIFT_TYPES`** – потребителят не може да добави въглен, а и не се записва в
  JSON. Създава се в движение в `Workshop.gifts_for()` за лошите деца.

---

### 5.2 `Child` (`models/child.py`)

**Class атрибут:** `MAX_WISHES = 3` – константа, споделена от всички обекти. Достъпва се
като `Child.MAX_WISHES` (и дори от шаблона: `child.MAX_WISHES`).

**Атрибути:** `id`, `name`, `age`, `city` (валидирани), `__behavior` (int, започва от 0),
`__wishes` (списък от `Gift`).

| Член | Тип | Описание |
|---|---|---|
| `name`, `city`, `age` | property + setter | валидация (вж. 4.1) |
| `behavior` | property (read-only) | точките |
| `is_nice` | property | `behavior >= 0` → добро (точно 0 също е добро!) |
| `mood_percent` | property | `max(0, min(100, 50 + behavior*5))` – за лентата в интерфейса; 50% = границата; ограничено в 0–100 |
| `add_good_deed()` | метод | `+1` |
| `add_bad_deed()` | метод | `−1` |
| `add_wish(gift)` | метод | 3 проверки по ред (виж по-долу), после добавя |
| `free_slots` | property | `3 − брой желания` |
| `set_wishes(gifts)` | метод | замества всичко наведнъж; при грешка връща старите |
| `wishes` | property | **копие** на списъка |
| `to_dict()` | метод | `id, name, age, city, behavior, wishes` (желанията само като `id`-та) |
| `from_dict(data, gifts_by_id)` | `@classmethod` | създава дете от JSON; желанията ги връзва с обектите от каталога |

**`add_wish(gift)` – 3 проверки (и в този ред):**
1. Вече има 3 желания → `ValueError("Не може повече от 3 желания!")`
2. `gift in self.__wishes` (работи през `Gift.__eq__` по `id`) → „вече е в писмото“
3. `not gift.is_suitable_for(self.age)` (**полиморфизъм**) → „не е подходящ за възраст…“

**`from_dict` е „толерантен“:** ако в JSON има желание за подарък, който вече не съществува,
или е неподходящ/над лимита, го **прескача** (`continue`) вместо да срине цялото приложение.

**Защо желанията се пазят като `id`-та, а не като цели подаръци?** Подаръкът живее на едно
място (каталога). Ако детето пази копие, при промяна на цена щеше да има две различни
версии. С `id`-та има **една истина**.

---

### 5.3 `Elf` (`models/elf.py`)

- Атрибути: `name` (валидиран), `specialty` (`"Играчка"` / `"Книга"` / `"Сладкиш"` / `None`),
  `__assigned`.
- `specialty = None` означава **помощник** – може да прави всичко.
- `can_make(gift)` → `specialty is None or gift.category() == specialty`.
- `assign(gift)` → ако `can_make`, добавя, иначе `ValueError("… прави само „…“")`.
- `assigned` → копие на списъка.
- `hours` → `round(sum(gift.production_time() ...), 2)`.
- `__str__` → `"Ели (Играчка)"` или `"Помощник (помощник)"`.

---

### 5.4 `Sleigh` (`models/sleigh.py`)

- Атрибути: `max_kg` (валидиран, > 0, float), `__gifts`.
- `load(gift)`:
  1. `weight = gift.weight()` (**полиморфизъм**)
  2. ако `round(load_kg + weight, 6) > max_kg` → `ValueError("… не се побира в шейната …")`
     и **товарът не се променя**
  3. иначе добавя
- `load_kg` → сбор на теглата, `round(…, 3)`.
- `free_kg` → `max_kg − load_kg`.
- `percent_full` → `min(100, round(load_kg*100/max_kg))`.
- `round(…, 6)` е заради грешките при дробни числа (float): 0.1+0.2 ≠ 0.3 точно.
- „Точно пълна“ шейна е позволена (`>` а не `>=`).

Шейната **не знае какви са подаръците** – само вика `weight()`.

---

### 5.5 `JsonStorage` и `GIFT_TYPES` (`models/storage.py`)

```python
GIFT_TYPES = {"Играчка": Toy, "Книга": Book, "Сладкиш": Sweet}
```

Това е **регистърът (registry)**: текстът от JSON (`"type": "Книга"`) → класът `Book`.
Нов вид подарък = нов клас + **един ред тук**.

- `save(children, gifts)` – строи речник `{"gifts": [...], "children": [...]}` с
  `to_dict()` на всеки (**полиморфизъм** – всеки подарък си знае полетата). Пише във
  `workshop.json.tmp` и после `os.replace()` – **атомарна замяна**: ако програмата се срине
  по средата на записа, оригиналният файл остава цял.
- `load()` – ако файлът липсва/е празен → `([], [])`. Иначе:
  1. първо създава подаръците (през `__make_gift`),
  2. прави речник `gifts_by_id`,
  3. после създава децата с `Child.from_dict(item, gifts_by_id)`.

  **Редът е важен:** децата сочат към подаръци по `id`, затова подаръците трябва да
  съществуват първи.
- `__make_gift(item)` – `@staticmethod`; търси класа в `GIFT_TYPES`; ако видът е непознат,
  хвърля `ValueError`.

Класът е **единственото място**, което знае за файловия формат.

---

### 5.6 `Workshop` (`models/workshop.py`) – „мозъкът“

**Конструктор:** `Workshop(storage, sleigh_max_kg=8.0)` – получава хранилището **отвън**
(**Dependency Injection**) и веднага зарежда `_children`, `_gifts`.
`SLEIGH_MAX_KG = 8.0` е константа на класа.

`switch_storage(storage)` – сменя хранилището (за тестове – да не пипат истинския файл).

| Метод | Какво прави |
|---|---|
| `children`, `gifts` | properties – **копия** на списъците |
| `gift_types()` | `{вид: EXTRA_FIELDS}` за формата за нов подарък |
| `find_child(id)`, `find_gift(id)` | линейно търсене; `None` ако няма |
| `add_child(name, age, city)` | създава `Child` (валидира се там), добавя, **записва**, връща го |
| `add_gift(kind, name, price, extra)` | намира класа в `GIFT_TYPES`, взима от `extra` само полетата от `EXTRA_FIELDS`, създава обекта, записва |
| `record_deed(child_id, kind)` | `"good"` → `add_good_deed()`, `"bad"` → `add_bad_deed()`, иначе грешка; записва |
| `write_letter(child_id, gift_ids)` | превръща `id`-тата в обекти, вика `child.set_wishes()`, записва |
| `gifts_for(child)` | добро → `child.wishes`; лошо → `[Coal()]` |
| `filter_gifts(category, sort_by)` | филтър по `category()`; ако `sort_by == "price"` → `sorted(gifts)` (през `__lt__`) |
| `days_to_christmas(today=None)` | дни до 25.12.; ако 25.12. е минала → следващата година; на самия 25.12. → 0 |
| `children_by_city()` | `[{"city": ..., "children": [...]}, ...]` – градове по азбука, деца по име |
| `pack_sleigh(gifts)` | нова `Sleigh`, товари по ред; които не се побират → `left_behind`; връща `(sleigh, left_behind)` |
| `assign_to_elves(gifts)` | създава 4 елфа (Ели–Играчка, Бук–Книга, Сладко–Сладкиш, Помощник); за всеки подарък: специалистите за вида, а ако няма – помощникът; от кандидатите избира с най-малко часове (`min(..., key=hours)`) |
| `report()` | сглобява цялата статистика за страницата `/report` |
| `__next_id(items)` | `max(id) + 1` (или 1 ако е празно) – `@staticmethod` |
| `__save()` | вика `storage.save(...)` |

**Защо `add_gift` е толкова кратък:**

```python
gift_class = GIFT_TYPES.get(kind)
fields = {field: extra.get(field) for field in gift_class.EXTRA_FIELDS}
gift = gift_class(self.__next_id(self._gifts), name, price, **fields)
```

`**fields` „разпъва“ речника на аргументи: `Toy(id, name, price, min_age=...)`. Няма нито
един `if kind == ...`. Затова нов вид подарък **не изисква промяна тук**.

**Какво е „пакетирането“ в `assign_to_elves`:** Подарък с вид „Въглен“ (или „Пъзел“) няма
специалист → отива при помощника. Подаръците се разпределят **балансирано** (най-малко
натоварения от специалистите).

**Какво връща `report()`** (речник, който шаблонът чете): `nice`, `naughty`, `deliveries`
(дете + подаръци), `total_hours`, `total_price`, `gift_count`, `by_category`,
`category_bars` (с проценти), `sleigh` (макс/натоварено/свободно/%/брой/останали),
`elves`. Всички изчисления са **тук**, не в шаблона.

---

### 5.7 `models/__init__.py` – единственият `workshop`

```python
workshop = Workshop(JsonStorage(DATA_PATH))
```

Python изпълнява този файл при първия `import models`. Създава се **един** обект `workshop`
за цялото приложение; всички контролери ползват същия (`from models import workshop`).
Това е **Singleton по същество** (чрез модул), не чрез специален клас.

---

## 6. Контролерите (Controllers)

Правило: контролерът прави 3 неща – **(1)** чете от заявката, **(2)** вика метод на
`workshop`, **(3)** връща шаблон или пренасочва. Никакви цикли, изчисления, четене на файлове.

### `main_controller.py` (Blueprint `main`, без префикс)

| URL | Функция | Какво прави |
|---|---|---|
| `GET /` | `index()` | `workshop.days_to_christmas()` → `index.html` |
| `GET /report` | `report()` | `workshop.report()` → `report.html` |
| `GET /route` | `route()` | `workshop.children_by_city()` → `route.html` |

### `gift_controller.py` (Blueprint `gifts`, префикс `/gifts`)

| URL | Функция | Какво прави |
|---|---|---|
| `GET /gifts/` | `list_gifts()` | чете `?category=` и `?sort=`, вика `filter_gifts()`; подава и списък категории за филтрите |
| `GET/POST /gifts/new` | `new_gift()` | POST: `workshop.add_gift(type, name, price, request.form)` → успех: `flash` + redirect към списъка; `ValueError` → `flash` грешка и показва формата отново със същите стойности |

### `child_controller.py` (Blueprint `children`, префикс `/children`)

| URL | Функция | Какво прави |
|---|---|---|
| `GET /children/` | `list_children()` | списък |
| `GET/POST /children/new` | `new_child()` | като при подарък |
| `GET /children/<int:child_id>` | `detail()` | ако няма такова дете → `abort(404)` |
| `POST /children/<id>/deed` | `deed()` | `record_deed(id, request.form["type"])`; flash „Записано! Мария има 6 точки“; redirect към детайла |
| `GET/POST /children/<id>/letter` | `letter()` | GET: форма с всички подаръци; POST: `write_letter(id, request.form.getlist("gifts"))` |

**Важни понятия:**
- **`<int:child_id>`** – параметър в URL; Flask го превръща в `int` (и ако не е число → 404).
- **`flash(msg, category)`** – съобщение, което се показва еднократно на следващата страница.
  Нуждае се от `secret_key`, защото се пази в cookie-сесия.
- **`redirect(url_for(...))`** – след успешен POST пренасочваме (**Post/Redirect/Get**
  шаблон), за да не се повтаря формата при F5.
- **`url_for('children.detail', child_id=1)`** – строи URL по името на функцията
  (`blueprint.функция`), така не пишеш адреси на ръка.
- Грешките от модела (`ValueError`) се хващат с `try/except` и се показват като червено
  flash съобщение. **Валидацията е в модела**, контролерът само показва резултата.

---

## 7. Шаблоните (Views)

**Jinja2** е шаблонен език: `{{ израз }}` – печата стойност; `{% команда %}` – логика (`for`,
`if`, `extends`, `block`); `{# коментар #}`.

### Наследяване на шаблони (template inheritance)

`base.html` е рамката. Съдържа `{% block title %}` и `{% block content %}`. Всяка друга
страница започва с `{% extends "base.html" %}` и попълва блоковете. Така менюто,
съобщенията и footer-ът са на **едно** място. (Има тест, че всяка страница разширява
`base.html`.)

В `base.html`:
- `url_for('static', filename='style.css')` – връзка към CSS.
- Менюто маркира активния линк: `request.endpoint == 'main.index'` / `request.blueprint == 'gifts'`.
- `get_flashed_messages(with_categories=true)` – показва flash съобщенията (`flash-success`
  / `flash-error`).

### Страниците

| Шаблон | Какво показва / интересни детайли |
|---|---|
| `index.html` | начало, дни до Коледа |
| `children/list.html` | списък деца |
| `children/new.html` | форма (запазва въведеното при грешка – `values=request.form`) |
| `children/detail.html` | профил: аватар (първата буква), точки, значка добро/лошо, лента `<progress>` с `mood_percent`, бутони за дела, 3 „слота“ за желания (`child.free_slots` празни) |
| `children/letter.html` | чекбокс за всеки подарък; **`gift.is_suitable_for(child.age)`** → неподходящите са `disabled`; показва `child.MAX_WISHES` |
| `gifts/list.html` | каталог с филтри и сортиране |
| `gifts/new.html` | **динамична форма:** вижда `gift_types.items()` и за всеки вид рисува радио бутон и неговите допълнителни полета от `EXTRA_FIELDS` – шаблонът **не знае** кои видове има. Превключването е само с CSS (без JavaScript) |
| `route.html` | нумериран списък на спирките (градове) |
| `report.html` | статистика, добри/лоши деца, шейна, елфи |
| `404.html` | страница за грешка |

### Правила за шаблоните (налагат се от тестове)

- Без изчисления (`+ - * / %`) – всичко се смята в модела (напр. `mood_percent`,
  `percent_full`, `category_bars[].percent`).
- Без външни връзки (CDN, `http://`), без `<script>` (**нито ред JavaScript**), без
  вграден CSS (`style=`/`<style>`) – целият стил е в `static/style.css`.
- Без сравнения на `category()` – разликите между видовете се решават чрез полиморфизъм.

---

## 8. Съхранение на данните (JSON)

`data/workshop.json`:

```json
{
  "gifts": [
    {"id": 1, "type": "Играчка", "name": "Плюшено мече", "price": 24.9, "min_age": 1},
    {"id": 5, "type": "Книга",   "name": "Приказки за лека нощ", "price": 19.9, "pages": 250},
    {"id": 7, "type": "Сладкиш", "name": "Шоколадов Дядо Коледа", "price": 6.5, "weight_g": 150}
  ],
  "children": [
    {"id": 1, "name": "Мария", "age": 7, "city": "София", "behavior": 5, "wishes": [2, 5, 8]}
  ]
}
```

- Подаръците имат `"type"` – по него `GIFT_TYPES` избира класа.
- Децата пазят желанията като **списък от `id`** на подаръци.
- **При всяка промяна** (`add_child`, `add_gift`, `record_deed`, `write_letter`) `Workshop`
  вика `__save()` → целият файл се презаписва.

**Сериализация (serialization):** обект → речник → JSON текст = `to_dict()` + `json.dump`.
**Десериализация:** JSON → речник → обект = `json.loads` + `from_dict()`.

---

## 9. Как са свързани класовете

### 9.1 Диаграма на класовете (UML-стил)

```
                      ┌────────────────────────────┐
                      │  Gift  «abstract»          │
                      │  - __price, _name, id      │
                      │  + category()   {abstract} │
                      │  + production_time() {abs} │
                      │  + weight()     {abstract} │
                      │  + is_suitable_for(age)    │
                      │  + describe(), to_dict()   │
                      │  + from_dict() «classmeth» │
                      │  + __eq__ __lt__ __str__   │
                      └──────────────▲─────────────┘
         ┌──────────────┬────────────┴────┬───────────────┐
    ┌────┴────┐    ┌────┴────┐       ┌────┴────┐     ┌────┴────┐
    │  Toy    │    │  Book   │       │  Sweet  │     │  Coal   │
    │ min_age │    │ pages   │       │ weight_g│     │ (фикс.) │
    └─────────┘    └─────────┘       └─────────┘     └─────────┘

 ┌───────────┐ 0..3 желания  ┌───────┐        ┌───────┐          ┌───────────┐
 │  Child    │──────────────►│ Gift  │◄───────│ Elf   │          │ Sleigh    │
 │ __wishes  │               └───────┘ assigned│__assigned        │ __gifts   │──► Gift
 └───────────┘                         └───────┘                  └───────────┘

 ┌───────────────────────────────────────────────────────────────────────────┐
 │ Workshop                                                                  │
 │  _children: [Child]   _gifts: [Gift]   __storage: JsonStorage             │
 │  създава: Sleigh, Elf, Coal (в методите си)                               │
 └───────────────────────────────────────────────────────────────────────────┘
          │ ползва                          │ ползва
          ▼                                 ▼
 ┌─────────────────┐   GIFT_TYPES    ┌────────────────────────┐
 │  JsonStorage    │────────────────►│ Toy / Book / Sweet     │
 └─────────────────┘                 └────────────────────────┘
```

### 9.2 Видове връзки

| Връзка | Пример | Обяснение |
|---|---|---|
| **Inheritance (is-a)** | `Toy` е `Gift` | наследяване |
| **Association/Aggregation (has-a)** | `Child` има `Gift` (желания); `Sleigh` има `Gift`; `Elf` има `Gift` | обектите-подаръци съществуват независимо – ако изтриеш шейната, подаръците остават |
| **Composition** | `Workshop` държи `_children` и `_gifts` | `Workshop` „притежава“ данните |
| **Dependency Injection** | `Workshop(JsonStorage(...))` | хранилището се подава отвън; `Workshop` не го създава сам → може да се подмени (тестове, друга база) |
| **Dependency (временна)** | `Workshop` → `Sleigh`, `Elf`, `Coal` | създава ги в метод, за кратко |
| **Registry/Lookup** | `GIFT_TYPES` | връзка „текст → клас“ |

### 9.3 Важна подробност: общи обекти

Подаръците в желанията на децата са **същите обекти**, както в каталога (`Workshop._gifts`):
`Child.from_dict` ги взима от `gifts_by_id`. Това е причината `__eq__` по `id` да е важен,
и защо `Child` пази `Gift` обекти, а в JSON – само `id`-та.

### 9.4 Кой кого знае (за слабо свързване – loose coupling)

```
Controllers  → знаят само Workshop
Workshop     → знае Child, Elf, Sleigh, Coal, JsonStorage, GIFT_TYPES
JsonStorage  → знае Child, Toy, Book, Sweet
Child        → знае Gift САМО като абстракция (вика is_suitable_for)
Elf, Sleigh  → знаят Gift САМО като абстракция (викат category/weight/production_time)
Gift         → не знае нищо за другите
```

`Child`, `Elf`, `Sleigh` **нямат import** на конкретни подаръци – работят с всичко, което
е `Gift`. Затова нов вид подарък не ги променя.

---

## 10. Пълни сценарии стъпка по стъпка

### Сценарий А: Стартиране на приложението

1. `python app.py` → `from controllers... import ...` → всеки контролер прави
   `from models import workshop`.
2. Първият `import models` изпълнява `models/__init__.py`:
   `Workshop(JsonStorage(".../data/workshop.json"))`.
3. `Workshop.__init__` вика `storage.load()`:
   - чете JSON, създава `Toy/Book/Sweet` обекти през `GIFT_TYPES`,
   - създава `Child` обекти и свързва желанията им с каталога.
4. `create_app()` регистрира 3-те Blueprint-а; Flask слуша.

### Сценарий Б: Добавяне на дете „Петя, 8, Бургас“

1. Формата `children/new.html` праща POST към `/children/new`.
2. `new_child()` вика `workshop.add_child("Петя", "8", "Бургас")`.
3. `Workshop.add_child`: `__next_id(self._children)` → напр. 6; `Child(6, "Петя", "8", "Бургас")`.
4. В `Child.__init__`: `self.age = "8"` → setter → `int("8")` = 8, в 1–14 ✓.
5. Добавя в `_children`, вика `__save()` → пише JSON (през `.tmp` + `os.replace`).
6. Контролерът: `flash("Петя е добавено…")` → redirect към `/children/`.
7. Ако беше възраст `"abc"` или `99` → `ValueError` от setter-а → контролерът го хваща →
   `flash(str(error), "error")` → формата се показва пак с въведените стойности.

### Сценарий В: Писмо до Дядо Коледа (дете на 5 г. избира Дрон)

1. `GET /children/2/letter` – рисува чекбокс за всеки подарък; `gift.is_suitable_for(5)`:
   Дрон (`min_age=10`) → `5 >= 10` е `False` → чекбоксът е `disabled`.
2. Ако някой заобиколи интерфейса и прати POST с Дрона: `write_letter(2, ["3"])` →
   `child.set_wishes([drone])` → `add_wish` → `is_suitable_for(5)` е `False` → `ValueError`.
3. `set_wishes` връща **старите** желания; контролерът показва грешката.
   (Моделът пази правилото дори ако интерфейсът е заобиколен.)

### Сценарий Г: Страница „Отчет“

1. `report()` → `workshop.report()`.
2. За всяко дете `gifts_for(child)`: добро → желанията; лошо → `[Coal()]`.
3. Всички подаръци се събират в един смесен списък `all_gifts`.
4. Полиморфно: `gift.category()` за броене по вид; `gift.production_time()` и `gift.price`
   за сумите.
5. `pack_sleigh(all_gifts)` → за всеки подарък `sleigh.load(gift)` вика `gift.weight()`;
   които не се побират (> 8 кг общо) → `left_behind`.
6. `assign_to_elves(all_gifts)` → разпределя към елфите; `elf.hours` сумира
   `production_time()`.
7. Шаблонът само показва готовите числа.

### Сценарий Д: Какво получава лошото дете

Георги има `behavior = -3` → `is_nice` е `False` → `gifts_for()` връща `[Coal()]`
(колкото и желания да е написал). Той е в „Лоши деца“ в отчета, а в маршрута има значка „въглен“.
Една добра постъпка го връща към −2 и т.н.; при `behavior = 0` вече е **добро** дете (`>= 0`).

---

## 11. Design patterns в проекта

| Pattern | Къде | Какво прави |
|---|---|---|
| **MVC** | цялата структура | разделя данни / показване / управление |
| **Application Factory** | `create_app()` | създава приложението във функция |
| **Blueprint** (Flask модулност) | `*_bp` | групира маршрути |
| **Facade** | `Workshop` | прост интерфейс към сложна система |
| **Dependency Injection** | `Workshop(storage)` | зависимостта се подава отвън |
| **Registry / Factory** | `GIFT_TYPES` + `add_gift` + `__make_gift` | създаване на обект по текстов ключ |
| **Template Method** (в смисъла на абстрактен клас) | `Gift.describe()` вика абстрактните методи | общ алгоритъм, различни стъпки |
| **Singleton** (чрез модул) | `models.workshop` | един общ обект |
| **Repository/Storage** | `JsonStorage` | изолира персистенцията |
| **Post/Redirect/Get** | контролерите | избягва повторно изпращане на форма |
| **Defensive copy** | `wishes`, `gifts`, `assigned` | не се издава вътрешното състояние |

**Open/Closed Principle** (от SOLID): „отворен за разширение, затворен за промяна“. Нов вид
подарък = нов клас, без да се променят `Workshop`, `Sleigh`, `Elf`, `Child`, шаблоните.
**Single Responsibility:** всеки клас има една работа (`Sleigh` – товар; `Elf` – работа;
`JsonStorage` – файлове).

---

## 12. Тестовете

162 теста с `unittest`. Стартират се с:

```bash
python -m unittest discover -s tests -t .
```

(или `python -m pytest`, ако е инсталиран pytest). Стилът се проверява с `flake8`.

| Файл | Какво проверява |
|---|---|
| `test_models.py` | `Child`, `Gift` и наследниците: валидации, лимит 3 желания, възраст, равенство, сортиране… |
| `test_workshop.py` | бизнес логиката: добавяне, дела, писмо, добри/лоши деца, филтър, отчет, елфи, шейна |
| `test_storage.py` | запис/четене на JSON, празен файл, непознат вид, временният файл |
| `test_routes.py` | HTTP маршрутите с тестовия клиент на Flask (статус кодове, flash, редиректи, 404) |
| `test_bonus.py` | тегло на подаръците, шейна, елфи, маршрут по градове |
| `test_puzzle_demo.py` | доказва, че `Puzzle` от `docs/` работи без промяна във `Workshop` |
| **`test_architecture.py`** | **автоматично налага правилата на проекта** (вж. долу) |

### `test_architecture.py` – най-интересният

Чете самия изходен код като дърво (`ast` модул) и проверява:

- **Моделите не импортират Flask**, и няма HTML низове в тях.
- **Няма `type()`, `isinstance(x, Toy)`, `hasattr()`, `getattr()`** в кода → чист полиморфизъм.
- Шаблоните **не сравняват `category() ==`**.
- Полиморфните методи се викат на ≥ 2 места.
- **Контролерите** нямат цикли, comprehension-и, аритметика; не отварят файлове; импортират
  от `models` само `workshop`.
- **Шаблоните** нямат аритметика, външни URL-и, `<script>`, вграден CSS; всички разширяват `base.html`.
- **Без база данни** (`sqlite3`, `sqlalchemy`…), `requirements.txt` е само Flask, JSON е валиден.
- **ООП чеклист:** абстрактен клас с ≥ 2 абстрактни метода; ≥ 4 наследника; `super()` в
  конструкторите и в друг метод; ≥ 3 private атрибута; ≥ 2 setter-а с `raise`;
  предефиниран специален метод; `behavior` не се сменя директно.

На защита можеш да кажеш: „правилата за архитектурата не са само обещание – има
автоматични тестове, които падат, ако някой ги наруши.“

---

## 13. Демото „Puzzle“ за защитата

Файлът `docs/puzzle_demo.py` **не е част от приложението**. Съдържа клас `Puzzle(Gift)`
(поле `pieces`; `category()="Пъзел"`; `production_time = 1 + pieces // 500`;
`weight = 0.1 + pieces * 0.0004`). Целта: **да покажеш на живо**, че наследяването +
полиморфизмът работят.

**Какво да направиш на защитата (≈ 1 минута):**

1. Копирай класа `Puzzle` в края на `models/gift.py`.
2. В `models/storage.py`: добави `Puzzle` към импорта и в регистъра:
   `GIFT_TYPES = {"Играчка": Toy, "Книга": Book, "Сладкиш": Sweet, "Пъзел": Puzzle}`
3. Рестартирай приложението.

**Резултат:** във формата за нов подарък се появява „Пъзел“ с поле „Брой части“; появява се
във филтъра на каталога, в писмото, в отчета (по вид), в шейната (с неговото тегло) и при
елфите (при помощника – защото няма специалист) – и `Workshop`, `Child`, `Elf`, `Sleigh`
и шаблоните **не са пипани**. Това е най-силното доказателство за ООП.

**Защо работи:** формата чете `workshop.gift_types()` (от `GIFT_TYPES`), `add_gift` ползва
`EXTRA_FIELDS`, останалите викат `weight()/production_time()/category()`.

---

## 14. Речник на термините

| Термин | Значение |
|---|---|
| **Class** | чертеж/шаблон за обекти |
| **Object / instance** | конкретен обект, създаден от клас |
| **Attribute** | променлива в обект (`self.name`) |
| **Method** | функция в клас |
| **Constructor (`__init__`)** | метод, който се вика при създаване на обект |
| **`self`** | самият обект, върху който се вика методът |
| **Property** | метод, който се чете като атрибут (`@property`) |
| **Getter / Setter** | четене / запис през property (с валидация) |
| **Private (`__x`)** | скрит атрибут (name mangling → `_Клас__x`) |
| **Protected (`_x`)** | конвенция „не пипай отвън“ |
| **Encapsulation** | скриване на данни и контролиран достъп |
| **Inheritance** | наследяване (is-a) |
| **Parent / superclass / base class** | класът, от който се наследява |
| **Child / subclass / derived class** | класът, който наследява |
| **`super()`** | достъп до родителя |
| **Override** | предефиниране на метод на родителя в наследника |
| **Polymorphism** | един интерфейс, много поведения |
| **Abstraction** | скриване на сложност, показване на същественото |
| **Abstract class (ABC)** | клас, от който не може да се прави обект директно |
| **`@abstractmethod`** | метод без реализация, който наследниците **трябва** да дадат |
| **`@classmethod`** | метод, който получава класа (`cls`) |
| **`@staticmethod`** | метод без `self`/`cls`, просто функция в класа |
| **Class attribute** | споделена между всички обекти променлива (`MAX_WISHES`) |
| **Dunder / magic method** | метод с `__име__` (`__eq__`, `__str__`, `__lt__`, `__hash__`) |
| **Operator overloading** | собствено поведение на оператори (`==`, `<`) |
| **Duck typing** | „ако се държи като подарък, е подарък“ – Python вика метода без да проверява тип |
| **Dependency Injection** | зависимост, подадена отвън |
| **Coupling** | колко класове зависят един от друг (ниско = добре) |
| **Cohesion** | колко е целенасочен един клас (високо = добре) |
| **Serialization** | обект → текст (JSON) |
| **Route** | връзка URL → функция във Flask |
| **Blueprint** | група маршрути |
| **Template** | HTML с Jinja2 команди |
| **Flash** | еднократно съобщение до потребителя |
| **Session / secret_key** | cookie, подписан с ключ; нужен за flash |
| **Validation** | проверка на входни данни |
| **MVC** | Model–View–Controller |
| **Unit test** | тест на малка част от кода |

---

## 15. Въпроси от комисията и отговори

**Общи ООП**

1. **Кои са 4-те принципа на ООП? Покажи ги в кода.**
   Вж. 4.5. Encapsulation: `Child.__behavior`; Inheritance: `Gift→Toy`; Polymorphism:
   `weight()`; Abstraction: `Gift(ABC)`.
2. **Каква е разликата между клас и обект?** Класът е чертежът (`Toy`), обектът е
   конкретно нещо (`Toy(1, "Мече", 24.9, 1)`).
3. **Какво е `self`?** Обектът, върху който се изпълнява методът.
4. **Какво е `__init__`?** Конструктор – вика се при създаване на обект и настройва атрибутите.
5. **Разлика между `_x` и `__x`?** `_x` е конвенция; `__x` Python преименува на `_Клас__x`
   (name mangling), за да не се пипа случайно отвън или от наследниците.
6. **Защо ползвате property вместо публични атрибути?** За да се изпълнява валидация при
   всяко задаване и да можем да направим атрибут read-only (`behavior`).
7. **Защо `wishes` връща `list(...)`?** Defensive copy – иначе отвън биха могли да добавят
   подарък и да заобиколят лимита 3 и проверката за възраст.
8. **Защо `Gift` е абстрактен?** „Подарък изобщо“ няма тегло/време; има конкретни видове.
   Абстрактният клас задължава всеки вид да реализира тези методи и забранява
   `Gift(...)` директно.
9. **Какво става, ако наследник не реализира абстрактен метод?** `TypeError` при опит да
   се създаде обект.
10. **Какво прави `super()`?** Вика метод на родителския клас (конструктор, `to_dict`), за да
    не се дублира код.
11. **Различни ли са overriding и overloading?** *Overriding* – наследникът пренаписва метод
    на родителя (`Toy.is_suitable_for`). *Overloading* – един метод с различни аргументи
    (Python няма истински; тук има *operator overloading*: `__eq__`, `__lt__`).
12. **Защо `__eq__` и `__hash__` заедно?** Ако дефинираш `__eq__`, Python премахва
    автоматичния `__hash__`; без него обектът не може да е в множество/ключ в речник.
    Равните обекти трябва да имат равен hash – затова `hash(self.id)`.
13. **Къде е полиморфизмът, без `if`?** `Sleigh.load` вика `gift.weight()`; `Elf.hours` сумира
    `production_time()`. Тестовете забраняват `type()`/`isinstance` към конкретни видове.
14. **Наследяване или композиция?** Наследяване при `Gift` (is-a). Композиция/агрегация
    навсякъде другаде: `Child` *има* желания, `Sleigh` *има* подаръци, `Workshop` *има*
    хранилище (has-a).
15. **Какво е дефанзивно програмиране тук?** Валидация в setter-ите, копия при връщане,
    всичко-или-нищо в `set_wishes`, атомарен запис на файла.

**Архитектура**

16. **Защо MVC?** Разделяне на отговорностите: модел (данни/правила), изглед (HTML),
    контролер (връзка). По-лесни тестове и промени.
17. **Защо контролерите нямат логика?** Логиката е в модела → тества се без Flask и се
    преизползва. Тест го налага.
18. **Какво е Blueprint?** Модул от маршрути, който се регистрира в приложението.
19. **Защо `Workshop` е отделен клас, а не всичко в контролерите?** Фасада: контролерите
    имат прост интерфейс; бизнес логиката е на едно място.
20. **Какво е Dependency Injection и защо?** `Workshop(storage)` получава хранилището отвън;
    в тестовете се подава друго (временен файл); в бъдеще – база данни, без промяна в `Workshop`.
21. **Защо валидацията е в модела, а не във формата/контролера?** Защото моделът е последната
    линия на защита – даже при директно извикване (тестове, друг интерфейс) правилата важат.
22. **Как добавяте нов вид подарък?** Нов клас, наследяващ `Gift`, + един ред в `GIFT_TYPES`
    (демо: `puzzle_demo.py`).
23. **Защо JSON, а не база данни?** Условие на заданието и простота; `JsonStorage` изолира
    това, така че сменяме само него при база данни.
24. **Защо `os.replace` с временен файл?** Атомарен запис – при срив по средата старият
    файл остава цял.
25. **Защо `Coal` не е в `GIFT_TYPES`?** Не се създава от потребителя и не се записва в JSON; генерира се при нужда.

**Специфични за логиката**

26. **Кое дете е „добро“?** `behavior >= 0` (0 е добро).
27. **Колко желания има детето?** До 3 (`MAX_WISHES`), без дубликати, подходящи по възраст.
28. **Как се избира елфът?** Специалистите за вида; ако няма → помощник; от кандидатите –
    най-малко натоварения.
29. **Какво става, ако шейната е пълна?** Подаръкът се добавя към `left_behind`, шейната не
    се променя (ValueError се хваща във `pack_sleigh`).
30. **Защо `round(..., 6)` в `Sleigh.load`?** Грешки при дробни числа (float).
31. **Защо контролерите пренасочват след POST?** Post/Redirect/Get – при F5 не се изпраща
    формата отново.

---

## 16. Слаби места и как да ги обясниш

Комисиите обичат честни отговори. Ето какво може да се попита „критично“:

| Слабо място | Честен отговор |
|---|---|
| `app.secret_key = "ho-ho-ho"` е в кода | За учебен проект; в реален проект идва от променлива на средата (environment variable). |
| `debug=True` | Само за разработка; в production се изключва. |
| Един общ обект `workshop` и запис на целия JSON при всяка промяна | Достатъчно за малък проект; няма защита при много едновременни потребители (не е thread-safe). За повече – база данни (и `JsonStorage` се подменя). |
| Няма изтриване/редакция на деца и подаръци | Извън обхвата на заданието. |
| Елфите се създават наново при всеки отчет (не се пазят) | Те са изчисление „как би се разпределила работата“, не данни; затова не са в JSON. |
| `Gift.id` и `Child.id` са прости числа `max+1` | Достатъчно без база данни. Няма проблем, докато няма изтриване. |
| Няма вход (login) / права | Не е в изискванията. |
| `Workshop` е доста голям клас | Може да се раздели (напр. отделен `Planner` за шейна и елфи); за размера на проекта е приемливо като фасада. |

---

## ✅ Кратка „шпаргалка“ за последната вечер

1. **MVC:** models = данни+правила; controllers = диригенти; templates = показване.
2. **4 принципа:** Encapsulation (`__behavior`, setter-и, копия) · Inheritance (`Gift` → `Toy/Book/Sweet/Coal`, `super()`) · Polymorphism (`weight()`, `production_time()`, `category()`, `is_suitable_for()`) · Abstraction (`Gift(ABC)`, `Workshop`, `JsonStorage`).
3. **Parent:** `Gift`. **Kids:** `Toy`, `Book`, `Sweet`, `Coal`. Другите класове не наследяват.
4. **Правило:** добро дете (`behavior >= 0`) → желанията; лошо → `Coal`.
5. **Лимити:** 3 желания, възраст 1–14, шейна 8 кг.
6. **Демото:** `Puzzle` – копираш класа, 1 ред в `GIFT_TYPES`, рестарт → работи навсякъде.
7. **Тестове:** 162; `test_architecture.py` налага правилата автоматично.
