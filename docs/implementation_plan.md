# implementation_plan.md — order of work

Today is Wed 2026-12-09, deadline Fri 2026-12-11. The assignment suggests ≈ 8 h; we plan ≈ 12 h to fit bonuses and design.
Rule: **every stage ends with something that runs.** Models first, console-verified, before any Flask.

## Schedule

| When | Stages | Hours |
|---|---|---|
| Wed (today) | 0 → 1 → 2 → 3 | ≈ 5 |
| Thu | 4 → 5 → 6 (bonuses) → 7 (design) | ≈ 6 |
| Fri morning | 8 (README, defense, final checks) | ≈ 1–2 |

## Stage 0 — Clean start (15 min)
- [ ] Create the structure from `build_plan.md` §2 (empty packages, `.gitignore`, `requirements.txt` with `flask`)
- [ ] Add `__init__.py` **only** in `models/`, `controllers/`, `tests/` (packages); `templates/`, `static/`, `data/`, `docs/` stay plain directories
- [ ] Mark `templates/` as "Template Folder" and `static/` as "Resource Root" in PyCharm (optional, nicer autocomplete)
- [ ] Remove old leftovers (no `.db`, no `config/ repositories/ services/ utils/`)
- [ ] Create venv, `pip install flask`, check `python --version` ≥ 3.10

## Stage 1 — Models, no Flask (spec: 2 h)
- [ ] `Gift(ABC)`: id, name, `__price` + property/setter (ValueError on negative), abstract `category()` and `production_time()`,
      `describe()`, `to_dict()`, `__str__`, `__eq__`, `__lt__`, `weight()`, `is_suitable_for(age)`
- [ ] `Toy`, `Book`, `Sweet`, `Coal` with `super().__init__()` and `to_dict()` via `super()`
- [ ] `Child`: `_age` property + setter (1–14), `__behavior` read-only, `__wishes` with `add_wish()` (max 3, min_age, duplicate), `wishes` returns a copy
- [ ] `tests/test_models.py`: `Gift(1,"x",5)` → `TypeError`; setters raise `ValueError`; `child.behavior = 5` fails; wishes copy is independent
- [ ] **Done when:** model tests are green and `print(gift)` shows different text per class

## Stage 2 — Workshop + JsonStorage (spec: 1 h)
- [ ] `JsonStorage.load/save` with `GIFT_TYPES` registry, atomic write, missing file → `([], [])`
- [ ] `Workshop`: `add_child`, `add_gift`, `find_child`, `find_gift`, `gifts_for`, `write_letter`, `record_deed`, `filter_gifts`, `report`
      — every mutation saves
- [ ] `models/__init__.py` creates the single `workshop` instance
- [ ] Write `data/workshop.json` seed (≥ 5 children, ≥ 8 gifts, edge cases from `build_plan.md` §5)
- [ ] `tests/test_storage.py`: round-trip, restart keeps data
- [ ] **Done when:** console script adds a child, restarts, and the child is still there; `report()` numbers are right by hand

## Stage 3 — Flask skeleton (spec: 2 h)
- [ ] `app.py` with `create_app()`, `secret_key`, 3 blueprints, 404 handler
- [ ] `base.html` (menu, title, flash area, snow/garland containers), `index.html` with countdown (`datetime`)
- [ ] `/gifts` and `/children` lists, `/children/<id>` detail (read-only for now)
- [ ] `static/style.css` — a **minimal** version just to be readable
- [ ] **Done when:** `python app.py` opens in the browser, all list pages render the seed data

## Stage 4 — Forms, deeds, letter (spec: 2 h)
- [ ] `/gifts/new` (type switcher), `/children/new` (validation via model `ValueError` → `flash`)
- [ ] `/children/<id>/deed` POST with redirect
- [ ] `/children/<id>/letter` with checkboxes of the catalog, error on 4th wish and on too-young toy
- [ ] `?category=` filter incl. unknown category handling
- [ ] **Done when:** every route from section 7 works by hand; wrong input shows an error flash, never a traceback

## Stage 5 — Report (spec: 1 h)
- [ ] `/report`: nice list, naughty list (coal instead of gifts), total hours, total price, count per category
- [ ] Model returns ready-to-show data incl. percentages for the CSS bars (templates do no math)
- [ ] `tests/test_routes.py`: test client hits all routes
- [ ] **Done when:** report matches a manual calculation for the seed data

## Stage 6 — Bonuses (≈ 1.5 h)
- [ ] `__lt__` + `sorted()` on the catalog (`?sort=price`)
- [ ] `Sleigh` + `Gift.weight()` + load bar in the report
- [ ] `Elf` + distribution by specialty in the report
- [ ] `/route`: children grouped by city
- [ ] `tests/test_architecture.py` (no flask in models, no `type()`/`isinstance` checks, no CDN, no db)
- [ ] `Puzzle` prepared in a separate file `docs/demo_puzzle.py.txt` (not wired in) for the live demo
- [ ] **Done when:** whole `unittest` suite is green

## Stage 7 — Wow design (≈ 2 h, time-boxed)
Order by visual impact per minute:
1. [ ] Variables, background gradient, typography, glass cards, buttons
2. [ ] Snow layers + garland lights (keep markup in `base.html` minimal)
3. [ ] Hero + countdown tiles + inline SVG tree/sleigh
4. [ ] Gift cards with ribbons, category pills, CSS-only type switcher on the add-gift form
5. [ ] Child detail: avatar, behavior meter, deed buttons
6. [ ] Letter page (parchment, 3 wish slots)
7. [ ] Report dashboard: stat tiles + CSS bar chart
8. [ ] Flash success/error styles, 404 page, responsive pass, reduced-motion pass
- [ ] **Done when:** screenshots at 1440 px and 390 px look good; no external requests in the browser network tab

## Stage 8 — README, defense, final checks (≈ 1.5 h)
- [ ] `README.md` (Bulgarian): author name, how to run (`pip install flask`, `python app.py`), table "principle → file → class → what to look at"
- [ ] `docs/defense.md` (Bulgarian): answers to all 7 sample questions with exact file/line references, plus the Puzzle live-demo steps
- [ ] Final checklist below
- [ ] Zip without `__pycache__` and `venv`; keep a backup copy; test unzip + run on a clean folder

## Final acceptance checklist (mirrors the grading table)

**OOP minimum (section 5):**
- [ ] ≥ 1 abstract class with ≥ 2 abstract methods
- [ ] ≥ 4 subclasses, each implementing the abstract methods
- [ ] `super()` in constructors and in ≥ 1 more method
- [ ] ≥ 3 private attributes reachable only via methods/`@property`
- [ ] ≥ 2 setters with validation raising `ValueError`
- [ ] ≥ 2 places looping over mixed gifts calling the same method
- [ ] ≥ 1 special method overridden

**MVC:** models have no flask/HTML · controllers have no logic · templates have no math

**Functionality:** `/` · `/gifts` (+filter) · `/gifts/new` · `/children` · `/children/new` · `/children/<id>` · `/children/<id>/deed` · `/children/<id>/letter` · `/report`

**Delivery:** zip · README · `workshop.json` with ≥ 5 children and ≥ 8 gifts · no `__pycache__` / `venv`

## Defense preparation (5 pts)
Rehearse the 7 sample questions out loud, in order:
1. Why is `Gift` abstract; what happens on `Gift(1,"x",5)`? → `TypeError`, show it.
2. Show a private attribute; what do we gain? → `__behavior`, only changes through deed methods.
3. Where is `super()` and why? → `Toy.__init__`, `Toy.to_dict`.
4. Show polymorphism; add a new gift type → **live Puzzle demo**.
5. Replace JSON with a DB → only `models/storage.py` changes (that's why `JsonStorage` exists).
6. Why age validation in the model? → one place of truth; the controller only catches and displays.
7. Trace "Добро дело": click → `POST /children/<id>/deed` → `child_controller.deed` → `workshop.record_deed` → `Child.add_good_deed` → `JsonStorage.save` → redirect → `GET /children/<id>` → `detail.html`.

## Working rules
- Commit after every stage (small, descriptive messages).
- Never skip the console check in Stage 1 — Flask bugs are much harder to find when the model is wrong.
- If time runs short, cut in this order: Elf → sleigh route → Sleigh → fancy CSS extras. Never cut tests of the core rules, README, or the data file.
