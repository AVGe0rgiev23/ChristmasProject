# ideas.md — Santa's Workshop («Работилницата на Дядо Коледа»)

Solo project · Python 3.10+ · Flask · MVC · OOP · UI and code comments in **Bulgarian**, identifiers in English.
Deadline: **Friday 2026-12-11**.

## 1. Goal

Maximum grade (6 = 90+ points) with a safety buffer: **100 core points + as many of the +10 bonus points as possible**,
plus a visual impression that makes the project memorable.

## 2. Where the points are (from the assignment, section 10)

| Criterion | Pts | How we make sure we get all of it |
|---|---|---|
| Abstraction | 10 | `Gift(ABC)` with 2 abstract methods; `TypeError` demo; `Workshop` hides all logic (controllers only call `workshop.report()`) |
| Encapsulation | 10 | `__price`, `__behavior`, `__wishes` (3+ private attrs); `@property` + setters raising `ValueError` for age and price; `wishes` returns a copy |
| Inheritance | 10 | `Toy/Book/Sweet/Coal(Gift)`, `super().__init__()` and `super().to_dict()`; `Sleigh`, `Elf` as bonus |
| Polymorphism | 10 | `category()`, `production_time()`, `weight()`, `is_suitable_for()`, `__str__`, `__lt__` called on mixed lists — **zero** `type()` / `isinstance` checks |
| MVC separation | 15 | Architecture tests that fail if models import flask, controllers do math, or templates compute |
| Functionality | 20 | All 9 routes from section 7 + seeded data covering every case |
| Validation | 10 | Model raises `ValueError`, controller catches and `flash`es; 404 page; bad `?category=`; bad POST data |
| Code quality | 5 | PEP 8 (`flake8` clean), docstrings/comments in Bulgarian, meaningful names |
| Design | 5 | See section 5 |
| Defense | 5 | `docs/defense.md` + the live Puzzle demo |

## 3. Core idea: "do exactly what the spec says, but provably"

Most students will lose points on small rule violations (a `type()` check, an `if` in a controller, arithmetic in a
template, a stray `.db` file). Our edge is **making the rules machine-checked** with `unittest`:

- `test_architecture.py`
  - no file in `models/` imports `flask`, and none contains HTML;
  - no `type(gift) ==` / `isinstance(` on gifts anywhere;
  - controllers contain no arithmetic or loops over business data (heuristic scan);
  - no CDN URLs (`http://`, `https://`) in `templates/` or `static/`;
  - no `*.db` / `sqlite` / `sqlalchemy` anywhere.
- `test_models.py` — Gift can't be instantiated, setters raise, wishes limit, min_age rule, behavior is read-only.
- `test_storage.py` — save → load round-trip, missing file returns two empty lists.
- `test_routes.py` — Flask test client hits all 9 routes (200 / 302 / 404).

Passing tests are also the answer to "how do you know it works?" at the defense.

## 4. Bonus plan (+10) — all six, cheaply, because the architecture allows it

| Bonus | Idea | Cost |
|---|---|---|
| **Sleigh** | `Sleigh(max_kg)`; every gift has polymorphic `weight()`; sleigh rejects gifts over capacity; report shows load bar | small |
| **Elves** | `Elf(name, specialty)`; `Workshop.assign_to_elves()` distributes gifts by `category()`; report section "Who makes what" | small |
| **Sleigh route** | `/route` — children grouped by city (a `Workshop.children_by_city()` dict) | tiny |
| **Sorting** | `Gift.__lt__` by price → `sorted(gifts)` on the catalog page (+ `?sort=price`) | tiny |
| **Tests** | the `unittest` suite above | medium, but doubles as safety net |
| **New gift type** | `Puzzle(Gift)` shipped **in a separate file/branch**, activated live at the defense to prove "no change in `Workshop`" | tiny |

Defense hook: *"Now I add a new gift type in front of you"* → create `Puzzle`, register in `GIFT_TYPES`, add one JSON
entry, refresh `/report` — it appears with correct hours/price/category. This is defense question #4 answered by doing it.

## 5. Design: the "wow" factor (pure HTML + CSS, no JS, no CDN)

**Concept: "Cozy magical night workshop"** — a deep midnight-green sky, warm gold light, red accents, glass-like cards.

Buildable with only handwritten CSS + inline SVG in `static/`:

1. **Falling snow** — 3 parallax layers of `radial-gradient` backgrounds animated with `@keyframes` on a fixed
   pseudo-element (no extra HTML nodes, no JS).
2. **Twinkling garland** — a string of coloured lights across the top of the nav (`::before` + staggered `animation-delay`).
3. **Hero** — big title with gold gradient text (`background-clip: text`), inline-SVG Christmas tree / sleigh silhouette,
   soft aurora gradient background slowly shifting.
4. **Countdown cards** — "До Коледа остават N дни" rendered as big glowing number tiles (N computed in Python, only displayed).
5. **Glass cards** — `backdrop-filter: blur`, thin gold border, lift + glow on hover.
6. **Gift catalog** — each card has a CSS-drawn ribbon/bow whose colour depends on category
   (Играчка = red, Книга = green, Сладкиш = gold, Въглен = dark grey); category filter as pill buttons (active state).
7. **Add-gift form** — **CSS-only type switcher**: radio buttons + general-sibling selectors show only the fields for the
   chosen type (min_age / pages / weight_g). No JS, works on old school browsers.
8. **Child detail page** — avatar circle with initial, **behavior meter** (bar from "naughty" to "nice" with a gold
   marker; width computed by the model/controller as a percentage), big round 👍/👎-style deed buttons with press animation.
9. **Letter page** — parchment-paper look, cursive font stack, wish slots as 3 "envelope pockets"; filled slots are
   gift cards, empty ones are dashed placeholders ("1/3, 2/3, 3/3"); unsuitable toys greyed out with an age badge.
10. **Report dashboard** — stat tiles (total hours, total price, nice/naughty counts), CSS bar chart per category
    (bar width = percentage from `report()`), nice list with ✨, naughty list with a coal piece.
11. **Flash messages** — success = green with ✔ sliding in; error = red with ✖ and a small shake — visually distinct (required).
12. Polish: custom `::selection`, focus rings, smooth transitions, responsive grid (works on a phone), and
    `@media (prefers-reduced-motion)` turns animations off.

**Constraints I respect:**
- everything in **one** `static/style.css`, organised in commented sections with CSS variables (`--red`, `--green`, `--gold`, `--snow`…);
- images only as **own SVG files** in `static/img/` or inline emoji (emoji can look flat on old Windows machines, so key visuals are SVG);
- fonts = system stacks only (nothing downloaded; offline-safe);
- design is only 5 points, so it is built **after** all functionality works and is time-boxed (~2 h).

## 6. Risks & mitigations

| Risk | Mitigation |
|---|---|
| Violating "no `type()` check" via `hasattr(gift, "min_age")` (spec sample does this) | `Gift.is_suitable_for(age)` — default `True`, `Toy` overrides |
| Old Flask / Python in the lab | Only features of Flask ≥ 2.2 and Python 3.10; test on 3.10 syntax; no `:has()` in CSS |
| Heavy CSS animations on weak PCs | Few animated layers, `will-change` only on snow, reduced-motion support |
| JSON corruption on crash | Write to `workshop.json.tmp`, then `os.replace` |
| Time | Core first (stages 1–5 of the spec), then bonuses, then design polish; each stage ends in a working state |
| Defense nerves | `docs/defense.md` with answers to all 7 sample questions + file/line pointers; rehearse the Puzzle demo twice |
| Leftover `.db` / unrelated folders from the old screenshot | Start clean from the spec's structure; `.gitignore` for `__pycache__`, `venv` |
