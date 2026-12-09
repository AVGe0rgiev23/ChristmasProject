<div align="center">

<img src="docs/img/banner.svg" alt="Работилницата на Дядо Коледа" width="100%">

<br>

**Уеб приложение, в което елфите четат писмата на децата, броят добрите дела,<br>изработват подаръците и товарят шейната на Дядо Коледа.**

<br>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![Архитектура](https://img.shields.io/badge/архитектура-MVC-f4c430?style=for-the-badge)
![ООП](https://img.shields.io/badge/парадигма-ООП-e5484d?style=for-the-badge)
![Данни](https://img.shields.io/badge/данни-JSON%20(без%20БД)-46e08a?style=for-the-badge)
![Тестове](https://img.shields.io/badge/тестове-162%20✔-2fbf71?style=for-the-badge)
![Стил](https://img.shields.io/badge/стил-flake8%20✔-7a5cff?style=for-the-badge)
![Без CDN](https://img.shields.io/badge/CSS-чист%2C%20без%20библиотеки-ff8a3d?style=for-the-badge)

<br>

[🚀 Стартиране](#-стартиране-за-1-минута) ·
[✨ Възможности](#-възможности) ·
[🧱 Архитектура](#-архитектура) ·
[🧬 Класове](#-карта-на-класовете) ·
[🎨 Дизайн](#-дизайн-система) ·
[🧪 Тестове](#-тестове) ·
[🧭 Принцип → файл → клас](#-карта-принцип--файл--клас)

<br>

<img src="docs/img/tour.gif" alt="Кратка обиколка на приложението" width="86%">

<sub>▲ Истинска обиколка на приложението – записана автоматично с браузър, не монтаж.</sub>

</div>

<br>

---

## 📖 Съдържание

1. [За проекта](#-за-проекта)
2. [Възможности](#-възможности)
3. [Галерия](#-галерия)
4. [Стартиране за 1 минута](#-стартиране-за-1-минута)
5. [Архитектура](#-архитектура)
6. [Структура на проекта](#-структура-на-проекта)
7. [Карта на класовете](#-карта-на-класовете)
8. [Карта: принцип → файл → клас](#-карта-принцип--файл--клас)
9. [Маршрути](#-маршрути)
10. [Формат на данните](#-формат-на-данните)
11. [Дизайн система](#-дизайн-система)
12. [Тестове и качество](#-тестове)
13. [Бонус функции](#-бонус-функции)
14. [Как се добавя нов вид подарък](#-как-се-добавя-нов-вид-подарък)
15. [Начин на работа с Git](#-начин-на-работа-с-git)
16. [Автор](#-автор)

---

## 🎅 За проекта

**„Работилницата на Дядо Коледа"** е учебен проект по програмиране, изграден изцяло на **Python и Flask** по архитектурата **MVC** и с обектно-ориентиран модел.

Идеята е проста и близка до всеки: *децата пишат писма до Дядо Коледа, а елфите в работилницата трябва да организират всичко преди Коледа.*

| 🧒 Децата | 🎁 Подаръците | 🧝 Елфите | 🛷 Шейната |
|:--|:--|:--|:--|
| имат възраст, град и точки за поведение | са от различен вид и се изработват за различно време | разпределят работата според специалността си | има ограничено товароносимост |

> **Основни принципи на проекта**
>
> - 🧱 **Строга архитектура** – моделът не знае нищо за Flask и HTML, контролерите нямат логика, шаблоните не смятат.
> - 🧬 **Истинско ООП** – абстрактен клас, наследяване, капсулация, полиморфизъм и специални методи.
> - 💾 **Без база данни** – всичко се пази в един JSON файл със сигурно (атомарно) записване.
> - 🎨 **Чист CSS** – без Bootstrap, без CDN, без JavaScript. Цялата анимация е в един файл.
> - 🧪 **Автоматична проверка** – 162 теста, които пазят дори правилата за архитектурата.

---

## ✨ Възможности

<table>
<tr>
<td width="50%" valign="top">

### 🎁 Каталог с подаръци
- Играчки, книги и сладкиши (и въглен за лошите деца 🪨)
- Филтриране по вид и сортиране по цена
- Всеки вид сам изчислява **времето за изработка** и **теглото** си
- Форма за нов подарък, която **се променя според вида** – само с CSS

### 👧 Деца и поведение
- Списък, подробна страница и добавяне на дете
- 👍 / 👎 добри и лоши дела с **жива скала на настроението**
- Валидиране на всяко поле, човешки съобщения за грешка

</td>
<td width="50%" valign="top">

### ✉️ Писма до Дядо Коледа
- Дете избира до **3 подаръка**
- Неподходящите за възрастта са **затъмнени** и недостъпни
- Лошите деца не получават подарък – получават въглен 🪨
- Дизайн на писмо върху хартия, с брояч на избраните

### 📊 Отчет за работилницата
- Общо време, обща стойност, брой подаръци
- Добри и лоши деца с техните подаръци
- Подаръци по вид с графика
- Натоварване на **шейната** и работа на **елфите**

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### 🛷 Бонуси
**Шейна** с лимит на теглото · **Елфи** със специалности и балансиране · **Маршрут** по градове · **Нов вид подарък** без промяна в останалия код (демо) · **Архитектурни тестове**

</td>
</tr>
</table>

---

## 📸 Галерия

### Компютър

<table>
<tr>
<td width="50%"><img src="docs/img/home-d.webp" alt="Начална страница"><br><sub><b>Начало</b> – елха от SVG, броячът до Коледа и навигация</sub></td>
<td width="50%"><img src="docs/img/gifts-d.webp" alt="Каталог"><br><sub><b>Каталог</b> – карти със значка за вида, филтри и сортиране</sub></td>
</tr>
<tr>
<td><img src="docs/img/gift-form-d.webp" alt="Форма за подарък"><br><sub><b>Нов подарък</b> – полетата се сменят според избрания вид (чист CSS)</sub></td>
<td><img src="docs/img/children-d.webp" alt="Деца"><br><sub><b>Деца</b> – настроение, град и бройка желания</sub></td>
</tr>
<tr>
<td><img src="docs/img/child-d.webp" alt="Дете"><br><sub><b>Дете</b> – скала на поведението, добри и лоши дела</sub></td>
<td><img src="docs/img/letter-d.webp" alt="Писмо"><br><sub><b>Писмо</b> – хартиен дизайн, неподходящите са затъмнени</sub></td>
</tr>
<tr>
<td><img src="docs/img/report-d.webp" alt="Отчет"><br><sub><b>Отчет</b> – шейна, елфи и графика по вид</sub></td>
<td><img src="docs/img/route-d.webp" alt="Маршрут"><br><sub><b>Маршрут</b> – спирките на шейната по градове</sub></td>
</tr>
</table>

### Телефон

Страниците са проверени на **1440 px** и **390 px** – без хоризонтално превъртане и без външни заявки.

<div align="center">
<img src="docs/img/phones.webp" alt="Мобилен изглед" width="100%">
</div>

---

## 🚀 Стартиране за 1 минута

> **Изисквания:** Python **3.10+** и пакетът **Flask**. Нищо друго – без база данни, без Node.js.

**1. Инсталиране на Flask**

```bash
pip install flask
```

или от файла с изискванията:

```bash
pip install -r requirements.txt
```

**2. Стартиране на приложението**

```bash
python app.py
```

> Сървърът тръгва в режим `debug=True` – при промяна на код се презарежда сам.

<details>
<summary><b>🪟 Работя на Windows и <code>python</code> не се стартира?</b></summary>

<br>

Ако `python` е блокиран от политика на компютъра (например в училище), използвайте лаунчъра `py`:

```bash
py -3.13 -m pip install flask
py -3.13 app.py
```

Така се ползва системният Python вместо този във виртуалната среда.

</details>

**3. Отворете браузъра на**

```
http://127.0.0.1:5000
```

Приложението тръгва с **готови демо данни** (6 деца и 9 подаръка) от `data/workshop.json`.

<details>
<summary><b>🧪 Пускане на тестовете и проверката на стила</b></summary>

<br>

```bash
python -m unittest discover -s tests -t .
```

```bash
pip install flake8
flake8 .
```

Очакван резултат: `Ran 162 tests … OK` и никакви съобщения от `flake8`.

</details>

<details>
<summary><b>🔄 Как да върна демо данните?</b></summary>

<br>

Всяка промяна се записва в `data/workshop.json`. За да започнете отначало, върнете файла от Git:

```bash
git checkout -- data/workshop.json
```

Ако файлът липсва или е празен, приложението не се чупи – стартира с празен списък.

</details>

---

## 🧱 Архитектура

Проектът следва **MVC** (Model – View – Controller). Всеки слой има една работа и не прави чужда.

```mermaid
flowchart LR
    U(["🧑 Браузър"]) -->|"HTTP заявка"| C

    subgraph CTRL["🎮 Controller · controllers/"]
        C["Blueprint маршрути<br/><i>приема заявката,<br/>вика модела,<br/>избира шаблон</i>"]
    end

    subgraph MODEL["🧠 Model · models/"]
        W["Workshop<br/><i>цялата логика</i>"]
        O["Gift · Child · Sleigh · Elf"]
        S[("📄 JsonStorage<br/>workshop.json")]
        W --> O
        W <--> S
    end

    subgraph VIEW["🖼️ View · templates/ + static/"]
        T["Jinja2 шаблони<br/>+ style.css<br/><i>само показват</i>"]
    end

    C -->|"workshop.метод()"| W
    W -->|"готови данни"| C
    C -->|"render_template(данни)"| T
    T -->|"HTML"| U

    style CTRL fill:#14301f,stroke:#46e08a,color:#e8fff3
    style MODEL fill:#2a2410,stroke:#f4c430,color:#fff7dc
    style VIEW fill:#1c1838,stroke:#7a5cff,color:#ece8ff
```

### Правилата на слоевете

| Слой | Какво **прави** | Какво **не** прави | Проверява се от |
|:--|:--|:--|:--|
| 🧠 **Model** | цялата логика, валидиране, изчисления, записване | не импортира Flask, не съдържа HTML | `ModelRulesTests` |
| 🎮 **Controller** | чете формата, вика `workshop`, избира шаблон, пази `flash` съобщения | няма цикли, сметки и достъп до файлове | `ControllerRulesTests` |
| 🖼️ **View** | показва данните, наследява `base.html` | няма изчисления, няма вграден CSS и JS | `TemplateRulesTests` |

### Пътят на една заявка – „Дете пише писмо"

```mermaid
sequenceDiagram
    autonumber
    actor Дете as 🧒 Браузър
    participant К as 🎮 child_controller
    participant Ц as 🧠 Workshop
    participant Д as 🧒 Child
    participant Х as 📄 JsonStorage

    Дете->>К: POST /children/5/letter  (gifts=1,4)
    К->>Ц: write_letter(5, [1, 4])
    Ц->>Ц: find_child(5) и find_gift(...)
    Ц->>Д: set_wishes(gifts)
    Д->>Д: брой ≤ 3? без дубликати? подходящи по възраст?
    alt нещо не е наред
        Д-->>Ц: ValueError("не е подходящ за възрастта")
        Ц-->>К: ValueError
        К-->>Дете: flash("error") + показва формата пак
    else всичко е наред
        Д-->>Ц: желанията са записани
        Ц->>Х: save(children, gifts)
        Х->>Х: пише във временен файл → os.replace()
        К-->>Дете: flash("success") + 302 Redirect
        Дете->>К: GET /children/5
    end
```

> 💡 След успешен POST винаги следва **пренасочване** (Post/Redirect/Get) – така „Опресняване" на страницата не изпраща формата втори път.

---

## 📂 Структура на проекта

```text
PythonProject/
│
├── 📄 app.py                    ← фабрика create_app(): регистрира blueprints и 404 страница
├── 📄 requirements.txt          ← единствената зависимост: flask
├── 📄 .flake8                   ← правила за стила (макс. дължина на ред 100)
├── 📄 .gitignore
│
├── 🧠 models/                   ← MODEL  (python пакет – има __init__.py)
│   ├── __init__.py              ← създава единствения обект `workshop` и пътя до данните
│   ├── gift.py                  ← Gift (абстрактен) + Toy · Book · Sweet · Coal
│   ├── child.py                 ← Child: желания, поведение, валидиране
│   ├── sleigh.py                ← Sleigh: товароносимост
│   ├── elf.py                   ← Elf: специалност и натоварване
│   ├── workshop.py              ← Workshop: ЦЯЛАТА бизнес логика
│   └── storage.py               ← JsonStorage + регистър GIFT_TYPES
│
├── 🎮 controllers/              ← CONTROLLER  (python пакет)
│   ├── main_controller.py       ← /  ·  /report  ·  /route
│   ├── gift_controller.py       ← /gifts/  ·  /gifts/new
│   └── child_controller.py      ← /children/…  (списък, детайл, дела, писмо)
│
├── 🖼️ templates/                ← VIEW  (Jinja2)
│   ├── base.html                ← общ шаблон: меню, flash съобщения, футър
│   ├── index.html · report.html · route.html · 404.html
│   ├── gifts/    list.html · new.html
│   └── children/ list.html · new.html · detail.html · letter.html
│
├── 🎨 static/
│   ├── style.css                ← ЦЯЛАТА дизайн система (≈ 720 реда, без библиотеки)
│   └── img/favicon.svg
│
├── 💾 data/
│   └── workshop.json            ← „базата данни" – деца и подаръци
│
├── 🧪 tests/                    ← 162 автоматични теста (unittest)
│   ├── test_models.py · test_storage.py · test_workshop.py
│   ├── test_routes.py · test_bonus.py · test_puzzle_demo.py
│   └── test_architecture.py     ← пази правилата от заданието
│
└── 📚 docs/
    ├── ideas.md · build_plan.md · implementation_plan.md
    ├── puzzle_demo.py           ← демо за нов вид подарък
    └── img/                     ← снимките и анимациите за този README
```

<details>
<summary><b>📦 Какво е „пакет" и защо има <code>__init__.py</code>?</b></summary>

<br>

Папка с файл `__init__.py` е **Python пакет** – може да се импортира (`from models import workshop`). Папка без него е обикновена директория. В проекта пакети са `models/` и `controllers/`; `templates/`, `static/` и `data/` съдържат файлове, не код, затова са обикновени директории.

</details>

---

## 🧬 Карта на класовете

```mermaid
classDiagram
    direction TB

    class Gift {
        <<abstract>>
        +EXTRA_FIELDS dict
        +id int
        +name str
        -__price float
        +price float
        +category()* str
        +production_time()* float
        +weight()* float
        +is_suitable_for(age) bool
        +describe() str
        +to_dict() dict
        +from_dict(data)$ Gift
        +специални методи: str · eq · hash · lt
    }
    class Toy {
        +min_age int
        +category() "Играчка"
        +production_time() 3
        +weight() 1.0
        +is_suitable_for(age) bool
    }
    class Book {
        +pages int
        +category() "Книга"
        +production_time() 1 + pages // 100
        +weight() 0.2 + pages × 0.001
    }
    class Sweet {
        +weight_g float
        +category() "Сладкиш"
        +production_time() 0.5
        +weight() weight_g / 1000
    }
    class Coal {
        +category() "Въглен"
        +production_time() 0.1
        +weight() 0.5
    }
    Gift <|-- Toy
    Gift <|-- Book
    Gift <|-- Sweet
    Gift <|-- Coal

    class Child {
        +MAX_WISHES = 3
        +id int
        +name str
        +city str
        +age int
        -__behavior int
        -__wishes list
        +behavior int
        +is_nice bool
        +mood_percent int
        +wishes list
        +free_slots int
        +add_good_deed()
        +add_bad_deed()
        +add_wish(gift)
        +set_wishes(gifts)
        +to_dict() dict
        +from_dict(data, gifts_by_id)$ Child
    }

    class Sleigh {
        +max_kg float
        -__gifts list
        +load_kg float
        +free_kg float
        +percent_full int
        +load(gift)
    }

    class Elf {
        +name str
        +specialty str
        -__assigned list
        +can_make(gift) bool
        +assign(gift)
        +assigned list
        +hours float
    }

    class JsonStorage {
        +path str
        +save(children, gifts)
        +load() tuple
    }

    class Workshop {
        -__children list
        -__gifts list
        -__storage JsonStorage
        +add_child()
        +add_gift()
        +record_deed()
        +write_letter()
        +gifts_for(child)
        +filter_gifts()
        +days_to_christmas()
        +children_by_city()
        +pack_sleigh()
        +assign_to_elves()
        +report() dict
    }

    Workshop o-- Child : управлява
    Workshop o-- Gift : управлява
    Workshop --> JsonStorage : записва чрез
    Workshop ..> Sleigh : създава
    Workshop ..> Elf : създава
    Child "1" o-- "0..3" Gift : желания
    Sleigh "1" o-- "*" Gift : товар
    Elf "1" o-- "*" Gift : възложени
```

> `*` след името на метод означава **абстрактен** метод, а `$` – `classmethod`. Специалните методи са `__str__`, `__eq__`, `__hash__` и `__lt__`.

### Подробно по класове

<details>
<summary><b>🎁 <code>Gift</code> – абстрактният родител (<code>models/gift.py</code>)</b></summary>

<br>

Не може да се създаде обект от `Gift` – опитът води до `TypeError`. Той дефинира **договора**, който всеки подарък трябва да изпълни.

| Член | Вид | Какво прави |
|:--|:--|:--|
| `category()` | абстрактен | името на вида („Играчка", „Книга" …) |
| `production_time()` | абстрактен | часове за изработка |
| `weight()` | абстрактен | тегло в килограми |
| `is_suitable_for(age)` | обикновен | по подразбиране `True`; `Toy` го заменя |
| `describe()` | обикновен | текст за показване, ползва `category()` и `production_time()` |
| `price` | свойство | валидира: число ≥ 0, иначе `ValueError`; стойността е в приватно `__price` |
| `name` | свойство | не може да е празно; `None` се третира като празно |
| `to_dict()` / `from_dict()` | сериализация | превръщане в/от речник за JSON |
| `__str__` `__eq__` `__hash__` `__lt__` | специални | четим текст, сравнение по `id`, сортиране по цена |
| `EXTRA_FIELDS` | клас атрибут | речник `{поле: етикет}` – от него се **изгражда формата** за нов подарък |

</details>

<details>
<summary><b>🧸 Наследниците – <code>Toy</code>, <code>Book</code>, <code>Sweet</code>, <code>Coal</code></b></summary>

<br>

| Клас | Допълнително поле | Време за изработка | Тегло | Особености |
|:--|:--|:--|:--|:--|
| `Toy` | `min_age` (0–14) | 3 ч. | 1.0 кг | `is_suitable_for(age)` сравнява с минималната възраст |
| `Book` | `pages` (≥ 1) | `1 + страници // 100` ч. | `0.2 + страници × 0.001` кг | по-дебела книга – повече труд |
| `Sweet` | `weight_g` (> 0) | 0.5 ч. | `грамове / 1000` кг | теглото е в грамове |
| `Coal` | – | 0.1 ч. | 0.5 кг | `id = 0`, цена `0`; награда за лошите деца |

Всички викат `super().__init__(...)`, а `to_dict()` разширява родителския чрез `super().to_dict()`.

</details>

<details>
<summary><b>🧒 <code>Child</code> (<code>models/child.py</code>)</b></summary>

<br>

| Член | Какво прави |
|:--|:--|
| `name`, `city`, `age` | свойства с валидиране (празно име, възраст извън 1–14 → `ValueError`) |
| `behavior` | **само за четене**; променя се единствено от `add_good_deed()` / `add_bad_deed()` |
| `is_nice` | `True`, ако точките са ≥ 0 |
| `mood_percent` | `50 + точки × 5`, ограничено между 0 и 100 – за скалата в интерфейса |
| `add_wish(gift)` | отказва при пълен лимит (3), дубликат (`__eq__`) или неподходяща възраст |
| `set_wishes(gifts)` | заменя всички желания **атомарно** – или всички, или нито едно |
| `wishes` | връща **копие** на списъка – външен код не може да го променя |
| `free_slots` | колко желания още могат да се добавят |
| `from_dict(data, gifts_by_id)` | пази само id-та на желанията; невалидни или липсващи се пропускат |

</details>

<details>
<summary><b>🛷 <code>Sleigh</code> и 🧝 <code>Elf</code></b></summary>

<br>

**`Sleigh(max_kg)`** – валидира лимита (> 0). Пази приватен списък `__gifts`. `load(gift)` добавя подарък или хвърля `ValueError("… не се побира в шейната")`. Свойствата `load_kg`, `free_kg` и `percent_full` се смятат от `weight()` на подаръците – **без да знае от какъв вид са**.

**`Elf(name, specialty=None)`** – `specialty` е името на вид подарък или `None` за „помощник", който прави всичко. `can_make(gift)` сравнява със `gift.category()`. `assign()` възлага, `hours` събира `production_time()`.

</details>

<details>
<summary><b>🧠 <code>Workshop</code> – фасадата на цялата логика (<code>models/workshop.py</code>)</b></summary>

<br>

| Метод | Какво прави |
|:--|:--|
| `children`, `gifts` | връщат **копия** на списъците |
| `gift_types()` | `{вид: клас}` – за да се построи формата без `if` |
| `find_child(id)`, `find_gift(id)` | търсене; при липса – `ValueError` |
| `add_child(...)`, `add_gift(kind, name, price, extra)` | създават обект, дават му следващо `id`, записват |
| `record_deed(id, kind)` | добро или лошо дело; връща детето |
| `write_letter(id, gift_ids)` | валидира и записва желанията на детето |
| `gifts_for(child)` | какво ще получи детето – неговите желания или **въглен** при лошо поведение |
| `filter_gifts(category, sort_by)` | филтриране и сортиране за каталога |
| `days_to_christmas(today=None)` | дни до 25 декември; приема дата, за да се тества |
| `children_by_city()` | деца, групирани по град и подредени по азбучен ред |
| `pack_sleigh(gifts)` | товари шейната; връща `(шейна, оставени)` – подаръците, които не са се побрали |
| `assign_to_elves(gifts)` | разпределя работата между елфите |
| `report()` | един речник с всичко за страницата „Отчет" |
| `switch_storage(storage)` | смяна на хранилището – ползва се от тестовете за изолация |

</details>

<details>
<summary><b>💾 <code>JsonStorage</code> и регистърът <code>GIFT_TYPES</code> (<code>models/storage.py</code>)</b></summary>

<br>

- **Атомарно записване:** данните се пишат във временен файл, който после заменя истинския с `os.replace()`. Ако програмата се прекъсне по средата, старият файл остава цял.
- **Устойчиво зареждане:** липсващ или празен файл → `([], [])`, не изключение.
- **Регистър на видовете:** `GIFT_TYPES = {"Играчка": Toy, "Книга": Book, "Сладкиш": Sweet}`. Зареждането търси класа по ключа `"type"` в JSON – затова нов вид подарък се добавя с **един ред**.

</details>

---

## 🧭 Карта: принцип → файл → клас

Къде точно в кода живее всеки основен принцип.

### 🏗️ Архитектура

| Принцип | Къде се вижда | Как |
|:--|:--|:--|
| **MVC разделение** | `models/` · `controllers/` · `templates/` | три отделни слоя; `test_architecture.py` пази границите |
| **Тънък контролер** | `controllers/*.py` | всеки маршрут: прочита формата → `workshop.метод()` → `render_template` / `redirect` |
| **Единствен вход към модела** | `models/__init__.py` | контролерите импортират само `workshop` |
| **Blueprints** | `app.py` + `controllers/` | `main_bp`, `gifts_bp`, `children_bp` – регистрирани във фабриката `create_app()` |
| **Наследяване на шаблони** | `templates/base.html` | всяка страница `{% extends "base.html" %}` |
| **Post / Redirect / Get** | всички POST маршрути | след успех – `redirect()`, а не директен `render_template` |
| **Flash съобщения** | `base.html` + контролерите | категории `success` и `error` с различен цвят |
| **Данни в JSON, без БД** | `models/storage.py` | `JsonStorage`, атомарно записване |

### 🧬 Обектно-ориентирано програмиране

| Принцип | Файл | Клас / метод |
|:--|:--|:--|
| **Абстракция** | `models/gift.py` | `Gift(ABC)` с три абстрактни метода |
| **Наследяване** | `models/gift.py` | `Toy`, `Book`, `Sweet`, `Coal` ← `Gift` |
| **`super()`** | `models/gift.py` | `__init__` на всички наследници и `to_dict()` |
| **Капсулация** | `gift.py`, `child.py`, `workshop.py`, `sleigh.py`, `elf.py` | приватни `__price`, `__behavior`, `__wishes`, `__gifts`, `__assigned`, `__children` |
| **Свойства с валидиране** | `gift.py`, `child.py`, `sleigh.py` | `@property` + `@x.setter`, които хвърлят `ValueError` |
| **Само за четене** | `models/child.py` | `behavior` няма setter; `wishes` връща копие |
| **Полиморфизъм** | `workshop.py`, `sleigh.py`, `elf.py` | викат `category()`, `production_time()`, `weight()`, `is_suitable_for()` без `if type(...)` |
| **Специални методи** | `models/gift.py` | `__str__`, `__eq__`, `__hash__`, `__lt__` |
| **`classmethod`** | `gift.py`, `child.py` | `from_dict(...)` |
| **Регистър вместо `if/elif`** | `models/storage.py` | `GIFT_TYPES` |
| **Данни, управлявани от класа** | `models/gift.py` | `EXTRA_FIELDS` → формата се изгражда сама |

### 🎨 Интерфейс

| Принцип | Файл | Как |
|:--|:--|:--|
| **Целият CSS на едно място** | `static/style.css` | без `<style>`, без `style=""` в шаблоните |
| **Без външни ресурси** | `templates/`, `static/` | без CDN, шрифтове от интернет и `@import` |
| **Без JavaScript** | `templates/` | превключвателят на видове и брояч на избрани са чист CSS |
| **Достъпност** | `static/style.css` | контраст ≥ 4.5 : 1, `prefers-reduced-motion`, видим фокус |

---

## 🔀 Маршрути

| Метод | Адрес | Контролер | Описание |
|:--:|:--|:--|:--|
| `GET` | `/` | `main_controller` | начална страница, дни до Коледа |
| `GET` | `/report` | `main_controller` | отчет: време, стойност, шейна, елфи, графика |
| `GET` | `/route` | `main_controller` | маршрут на шейната по градове |
| `GET` | `/gifts/` | `gift_controller` | каталог; параметри `?category=` и `?sort=price` |
| `GET` `POST` | `/gifts/new` | `gift_controller` | форма за нов подарък |
| `GET` | `/children/` | `child_controller` | списък на децата |
| `GET` `POST` | `/children/new` | `child_controller` | добавяне на дете |
| `GET` | `/children/<id>` | `child_controller` | подробности за дете |
| `POST` | `/children/<id>/deed` | `child_controller` | добро или лошо дело |
| `GET` `POST` | `/children/<id>/letter` | `child_controller` | писмо до Дядо Коледа |
| — | *всичко останало* | `app.py` | собствена **404** страница |

---

## 💾 Формат на данните

Файлът `data/workshop.json` е единственото хранилище. Желанията на децата се пазят само като **номера на подаръци**, не като копия.

```json
{
  "gifts": [
    {"id": 2, "type": "Играчка", "name": "Конструктор", "price": 59.9, "min_age": 6},
    {"id": 5, "type": "Книга",   "name": "Приказки за лека нощ", "price": 19.9, "pages": 250},
    {"id": 8, "type": "Сладкиш", "name": "Медени курабии", "price": 8.9, "weight_g": 300}
  ],
  "children": [
    {"id": 1, "name": "Мария", "age": 7, "city": "София", "behavior": 5, "wishes": [2, 5, 8]}
  ]
}
```

| Поле | Значение |
|:--|:--|
| `type` | ключът в регистъра `GIFT_TYPES` – по него се избира класът |
| `min_age` · `pages` · `weight_g` | специфичните полета на съответния вид |
| `behavior` | точки за поведение (добро дело +1, лошо −1) |
| `wishes` | номера на подаръци (най-много 3) |

---

## 🎨 Дизайн система

Целият изглед е в **един файл** – `static/style.css` – без нито един ред JavaScript.

<table>
<tr>
<td width="50%" valign="top">

### 🌌 Атмосфера
- **Аврора** – бавно движещи се светли петна зад всичко
- **Три слоя сняг** с различна скорост и размер, анимирани само с `transform` (плавно и евтино за процесора)
- **Светеща гирлянда** под менюто – всяка крушка премигва в свой ритъм
- **Стъклени карти** – полупрозрачен фон с размазване на задния план

</td>
<td width="50%" valign="top">

### 🧩 Интерактивност без JavaScript
- **Превключвател на видове** – радио бутони + съседни селектори (`:checked ~ …`) показват нужните полета
- **Брояч на избраните подаръци** – CSS `counter`
- **Скали** – `<progress>`, без вградени стилове
- **Хартиено писмо** с лек наклон и сянка

</td>
</tr>
</table>

### 🎨 Палитра

| Цвят | Роля | Код |
|:--|:--|:--|
| 🟨 Злато | заглавия, активно меню, акценти | `#f5c542` · по-светло `#ffe08a` |
| 🟩 Борово зелено | добри деца, успех, графики | `#1f6b45` · светло `#4be38a` |
| 🟥 Червено | лоши деца, грешки, основни бутони | `#c62828` · светло `#ff7b7b` |
| 🟦 Нощно синьо | фон | `#0b1f2a` · `#0e2a33` |
| ⬜ Сняг и мастило | текст и карти | `#f8fbff` · `#e9f1f5` · приглушено `#a9bcc6` |

Всички цветове са CSS променливи в началото на `style.css` – смяната на темата е на едно място.

### ♿ Достъпност

- 13 цветови двойки текст/фон са проверени за контраст **≥ 4.5 : 1**
- `prefers-reduced-motion` спира сняг, гирлянда и анимации за хора, които са го поискали
- Видим фокус при навигация с клавиатура
- Семантични тагове и `<label>` към всяко поле

### 📱 Адаптивност

Проверено на **1440 px** и **390 px** – без хоризонтално превъртане. На телефон менюто се пренарежда, а картите минават в една колона.

---

## 🧪 Тестове

Проектът има **162 автоматични теста**, написани с вградения `unittest` – не е нужна допълнителна библиотека.

```bash
python -m unittest discover -s tests -t .
```

| Файл | Тестове | Какво проверява |
|:--|:--:|:--|
| `test_models.py` | 27 | валидиране, абстрактния клас, специалните методи, поведение и желания |
| `test_storage.py` | 8 | записване и зареждане, празен и липсващ файл, повредени записи |
| `test_workshop.py` | 27 | бизнес логиката – писма, дела, филтри, отчет, дни до Коледа |
| `test_routes.py` | 48 | всички страници и форми през тестов клиент на Flask |
| `test_bonus.py` | 19 | шейна, елфи и маршрут |
| `test_puzzle_demo.py` | 6 | нов вид подарък работи без промяна в `Workshop` |
| `test_architecture.py` | 27 | правилата за MVC и ООП директно в изходния код |

### 🛡️ Изолация

Тестовете за маршрути **никога не пипат истинските данни** – работят с временно копие на JSON файла, подменено чрез `workshop.switch_storage()`.

### 🏗️ Архитектурни тестове

`test_architecture.py` чете кода като дърво (`ast`) и **пада**, ако някой наруши правило:

| Група | Какво забранява / изисква |
|:--|:--|
| 🧠 **Модел** | импорт на Flask, Werkzeug или Jinja2; HTML в низове |
| 🧬 **Полиморфизъм** | `type()`, `isinstance()` към конкретен вид, `hasattr()` / `getattr()`, сравнение на `category()` в шаблон |
| 🎮 **Контролери** | цикли, сметки, четене на файлове; импорт на нещо различно от `workshop` |
| 🖼️ **Шаблони** | аритметика в `{{ }}`, външни адреси, вграден CSS, `<script>`; задължително `extends "base.html"` |
| 💾 **Данни** | `*.db` файлове, `sqlite3`, SQLAlchemy и други; в `requirements.txt` само Flask |
| 🧬 **ООП минимум** | ≥ 2 абстрактни метода, ≥ 4 наследника, `super()`, ≥ 3 приватни атрибута, ≥ 2 валидиращи сетъра, презаписан специален метод |

### 🧹 Стил на кода

```bash
flake8 .
```

Настройките са във `.flake8`. Кодът е без нито едно предупреждение.

---

## 🛷 Бонус функции

<table>
<tr>
<td width="25%" valign="top" align="center">

### 🛷
**Шейна**

Има максимално тегло (8 кг). Подаръците се товарят до лимита, а останалите се показват като „оставени". Теглото идва от полиморфния `weight()`.

</td>
<td width="25%" valign="top" align="center">

### 🧝
**Елфи**

Четири елфа – за играчки, за книги, за сладкиши и един помощник. Специалистите взимат своето първо, останалото отива при най-малко натоварения.

</td>
<td width="25%" valign="top" align="center">

### 🗺️
**Маршрут**

Децата са групирани по град, а градовете – по азбучен ред. Всеки град е спирка с номер на пътека от светлини.

</td>
<td width="25%" valign="top" align="center">

### 🧩
**Нов вид подарък**

`docs/puzzle_demo.py` показва, че нов вид се вписва само с нов клас и един ред в регистъра.

</td>
</tr>
</table>

---

## 🧩 Как се добавя нов вид подарък

Благодарение на полиморфизма и регистъра `GIFT_TYPES` не е нужно да се пипа `Workshop`, шаблоните или контролерите.

**1.** Нов клас в `models/gift.py` – наследява `Gift` и реализира трите абстрактни метода:

```python
class Puzzle(Gift):
    EXTRA_FIELDS = {"pieces": "Брой части"}

    def __init__(self, gift_id, name, price, pieces):
        super().__init__(gift_id, name, price)
        self.pieces = pieces            # минава през сетъра по-долу

    @property
    def pieces(self):
        return self._pieces

    @pieces.setter
    def pieces(self, value):
        value = int(value)
        if value < 1:
            raise ValueError("Пъзелът трябва да има поне 1 част.")
        self._pieces = value

    def category(self):
        return "Пъзел"

    def production_time(self):
        return 1 + self.pieces // 500

    def weight(self):
        return 0.1 + self.pieces * 0.0004
```

**2.** Един ред в `models/storage.py`:

```python
GIFT_TYPES = {"Играчка": Toy, "Книга": Book, "Сладкиш": Sweet, "Пъзел": Puzzle}
```

**3.** Рестартирайте приложението. „Пъзел" вече се вижда във формата за нов подарък, в каталога, в писмото, в отчета по вид, в шейната и при елфите.

> Пълният работещ пример е в [`docs/puzzle_demo.py`](docs/puzzle_demo.py), а [`tests/test_puzzle_demo.py`](tests/test_puzzle_demo.py) доказва, че `Workshop` остава непроменен.

---

## 🌿 Начин на работа с Git

Проектът е разработван **на етапи**, с клонове, задачи и милениуми в GitHub.

```mermaid
flowchart LR
    A["feature/models<br/><i>Gift · Child · Workshop · JSON</i>"] --> B["feature/flask-skeleton<br/><i>фабрика · blueprints · base.html</i>"]
    B --> C["feature/forms-letter<br/><i>форми · дела · писма</i>"]
    C --> D["feature/report<br/><i>отчет и статистики</i>"]
    D --> E["feature/design<br/><i>дизайн система</i>"]
    E --> F["feature/bonuses<br/><i>шейна · елфи · маршрут · тестове</i>"]
    F ==> M(["🌲 main"])

    style M fill:#14301f,stroke:#46e08a,color:#e8fff3,stroke-width:3px
```

| Етап | Милениум | Съдържание |
|:--:|:--|:--|
| 1 | Models | `Gift`, наследниците и `Child` |
| 2 | Workshop and JSON storage | `Workshop`, `JsonStorage` |
| 3 | Flask skeleton | фабрика, blueprints, `base.html` |
| 4 | Forms, deeds, letter | форми, дела, писма |
| 5 | Report | отчет и статистики |
| 6 | Bonuses | шейна, елфи, маршрут, тестове |
| 7 | Design | цялата визия |
| 8 | README, defense, delivery | документация и предаване |

**Правила за комитите:** един комит = една логична промяна, ясно съобщение на български, без смесване на различни неща.

---

## 👤 Автор

<div align="center">

**AVGe0rgiev23**

Учебен проект по програмиране · 11. клас

<br>

<img src="docs/img/banner.svg" alt="" width="40%">

<sub>Весела Коледа! 🎄</sub>

</div>
