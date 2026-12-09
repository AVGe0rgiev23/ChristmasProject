# build_plan.md — what we build and with what

## 1. Technology stack (nothing outside the assignment's rules)

| Layer | Choice | Notes |
|---|---|---|
| Language | Python 3.10+ | `abc`, `json`, `datetime`, `os`, `unittest` from the standard library |
| Web | Flask 3 (the only entry in `requirements.txt`) | Blueprints, `flash`, `abort`, `url_for` |
| Templates | Jinja2 with inheritance (`base.html`) | no calculations in templates |
| Style | Plain CSS in `static/style.css` + own SVG in `static/img/` | no Bootstrap, no CDN, no JS needed |
| Storage | `data/workshop.json` via `JsonStorage` | no database, no ORM |
| Tests | `unittest` (+ Flask test client) | bonus |
| Lint | `flake8` locally (PEP 8) | not a runtime dependency |

## 2. Final folder structure (matches section 3 of the assignment; extras marked +)

```
PythonProject/                     # = santa_workshop/ from the assignment
├── app.py                         # create_app(), registers blueprints, error handlers
├── README.md                      # authors, how to run, WHERE each OOP principle is (file + class)
├── requirements.txt               # flask
├── .gitignore                     # __pycache__/, venv/, *.log
├── models/
│   ├── __init__.py                # creates THE single `workshop` object
│   ├── gift.py                    # Gift(ABC), Toy, Book, Sweet, Coal (+ Puzzle for the demo, kept aside)
│   ├── child.py                   # Child
│   ├── workshop.py                # Workshop — all business logic
│   ├── storage.py                 # JsonStorage + GIFT_TYPES registry
│   ├── elf.py                     # + bonus: Elf
│   └── sleigh.py                  # + bonus: Sleigh
├── controllers/
│   ├── __init__.py
│   ├── main_controller.py         # /  /report  /route (+ sleigh route bonus)
│   ├── gift_controller.py         # /gifts  /gifts/new
│   └── child_controller.py        # /children ...
├── templates/
│   ├── base.html                  # menu, title, flash area, snow/garland markup
│   ├── index.html
│   ├── report.html
│   ├── route.html                 # + bonus: children grouped by city
│   ├── 404.html                   # + friendly error page
│   ├── gifts/    list.html, new.html
│   └── children/ list.html, new.html, detail.html, letter.html
├── static/
│   ├── style.css                  # the ONLY stylesheet
│   └── img/                       # + own SVGs (tree, sleigh, ribbon, coal)
├── data/
│   └── workshop.json              # ≥ 5 children and ≥ 8 gifts
├── tests/                         # + bonus
│   ├── test_models.py
│   ├── test_storage.py
│   ├── test_routes.py
│   └── test_architecture.py
└── docs/                          # + ideas.md, build_plan.md, implementation_plan.md, defense.md
```

### Python package or plain directory?

A folder is a **Python package** only if it contains `__init__.py` (PyCharm shows it with a dotted-folder icon).
Folders with code we `import` must be packages; folders with files only served or read must stay plain directories.

| Folder | Type | Why |
|---|---|---|
| `models/` | **Python package** (`__init__.py`) | imported as `from models import workshop`; `__init__.py` creates the single `workshop` object |
| `controllers/` | **Python package** (`__init__.py`) | imported as `from controllers.child_controller import children_bp` |
| `tests/` | **Python package** (`__init__.py`) | lets `python -m unittest discover -s tests -t .` import `models` and `app` reliably |
| `templates/` | plain directory | Jinja2 files only; Flask finds it by name, never imported |
| `static/` (and `static/img/`) | plain directory | CSS and SVG served to the browser |
| `data/` | plain directory | `workshop.json` only, read by `JsonStorage` |
| `docs/` | plain directory | Markdown notes |
| project root | plain directory | contains `app.py`, run with `python app.py` from here so imports resolve |

Rule of thumb: **if Python `import`s it, it's a package; if it's only opened as a file, it's a normal directory.**
Never put `__init__.py` in `templates/`, `static/`, `data/` or `docs/`.

Removed from the old screenshot: `config/`, `repositories/`, `services/`, `utils/`, `story_assistant.db`, `run_test.log`.

## 3. Model design (OOP map)

```
Gift (ABC)                 id, name, __price (property+setter: no negatives → ValueError)
 ├─ abstract: category(), production_time()
 ├─ concrete: describe(), to_dict(), __str__(), __lt__() (by price), __eq__() (by id)
 ├─ polymorphic hooks:  weight() (kg), is_suitable_for(age) -> True by default
 ├─ Toy(min_age)        "Играчка", 3 h, is_suitable_for overrides, to_dict via super()
 ├─ Book(pages)         "Книга",   1 + pages // 100
 ├─ Sweet(weight_g)     "Сладкиш", 0.5 h
 └─ Coal()              "Въглен",  0.1 h, price 0

Child                      id, name, _age (property+setter 1..14), city,
                           __behavior (read-only property), __wishes (copy on read)
                           add_good_deed(), add_bad_deed(), add_wish(gift), is_nice, to_dict()
                           MAX_WISHES = 3

Workshop                   children, gifts, __storage  — the abstraction layer
                           add_child, add_gift, find_child, find_gift, gifts_for(child),
                           write_letter(child_id, gift_ids), report(), filter_gifts(category),
                           children_by_city(), assign_to_elves(), load_sleigh()
                           persists after EVERY mutation

JsonStorage                __path; load() -> (children, gifts); save(children, gifts)
                           atomic write (.tmp + os.replace); missing file -> ([], [])
Elf(name, specialty)       + bonus      Sleigh(max_kg)   + bonus (rejects gifts over capacity)
```

**Where polymorphism lives (need ≥ 2, we have 6):**
1. `Workshop.report()` → `category()` + `production_time()` + `price`
2. `Workshop.gifts_for(child)` / report total hours
3. Gift catalog template → `gift.describe()`
4. `sorted(gifts)` → `__lt__`
5. `Sleigh.load()` → `weight()`
6. `Child.add_wish()` → `gift.is_suitable_for(age)`

**Rules for letter validation:** max 3 wishes (model), min_age (model), no duplicates (model), gift must exist (workshop).
The controller only forwards form data and shows the `ValueError` message.

## 4. Routes

| Method | URL | Controller → Model call |
|---|---|---|
| GET | `/` | `workshop.days_to_christmas()` |
| GET | `/gifts[?category=&sort=]` | `workshop.filter_gifts(category)` |
| GET, POST | `/gifts/new` | `workshop.add_gift(kind, **fields)` |
| GET | `/children` | `workshop.children` |
| GET, POST | `/children/new` | `workshop.add_child(name, age, city)` |
| GET | `/children/<id>` | `workshop.find_child(id)` or 404 |
| POST | `/children/<id>/deed` (`type=good|bad`) | `child.add_good_deed()/add_bad_deed()` via `workshop.record_deed(id, type)` then redirect (PRG) |
| GET, POST | `/children/<id>/letter` | `workshop.write_letter(id, gift_ids)` |
| GET | `/report` | `workshop.report()` |
| GET | `/route` *(bonus)* | `workshop.children_by_city()` |

Rules: every mutating POST ends in `redirect` (Post/Redirect/Get); every mutation calls `storage.save`.

## 5. JSON format (`data/workshop.json`)

```json
{
  "gifts":    [{"id": 1, "type": "Играчка", "name": "Плюшено мече", "price": 24.9, "min_age": 3}],
  "children": [{"id": 1, "name": "Мария", "age": 7, "city": "София", "behavior": 4, "wishes": [1, 4]}]
}
```
Wishes are stored as gift ids and re-linked on load. `Coal` is never stored (created on the fly for naughty children).
Seed data (≥ 5 children, ≥ 8 gifts) deliberately includes: one naughty child, one child with exactly 3 wishes, one toy with a
high `min_age`, children from the same city (for `/route`), and all 3 stored gift types.

## 6. Design system (for `static/style.css`)

- **Palette (CSS variables):** `--night #0b1f2a`, `--pine #14532d`, `--red #c62828`, `--gold #f5c542`, `--snow #f8fbff`, `--ink #e9f1f5`.
- **Typography:** `Georgia`/serif headings, system sans for body, cursive stack for the letter; sizes via `clamp()`.
- **Components:** nav + garland, hero, countdown tile, glass card, category pill, gift card with ribbon, form field + label,
  button (primary red / secondary gold / ghost), deed buttons, behavior meter, stat tile, CSS bar chart, flash (success/error), parchment letter.
- **Effects:** 3-layer snow, twinkle lights, gradient-shifting background, hover lift, button press, flash slide-in / shake.
- **Responsive:** CSS grid `auto-fit, minmax(240px, 1fr)`; menu wraps on small screens.
- **Accessibility:** contrast ≥ 4.5:1, visible focus, `prefers-reduced-motion`.
- **Order inside the file:** variables → reset → layout → effects → components → pages → media queries.

## 7. Quality gates (what "done" means)

- All tests green: `python -m unittest discover -s tests`
- `flake8` clean (line length 100 allowed)
- Bulgarian comments/docstrings on every class and public method
- App starts with `python app.py` on a machine with only `pip install flask`
- No external URL in templates/CSS; works with the network off
