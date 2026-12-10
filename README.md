# IMM Course Builder

A faculty tool for Istituto Marangoni Miami. Faculty build a Canvas-ready course (syllabus in the approved IMM template, weekly lesson plans, readings, graded activities, discussions, midterm and final exams or projects) from the catalog description. They draft the content by pasting AI prompts into Claude, then send the course to a program leader for review.

Live site: https://mallenjohnson-del.github.io/imm-course-builder/

The app runs entirely in the browser. It has no server and no database. Drafts are saved in the faculty member's own browser and travel between people as `.imm.json` files. No student information goes into the app.

## What is in this repository

| Path | What it is | Edit it? |
|---|---|---|
| `index.html` | The app GitHub Pages serves. It is **built** from the files below and contains built-in copies of all data, so it also works offline. | No. Rebuild it with `build.py`. |
| `version.json` | The current version number. Open copies of the app compare against it and show a "newer version" banner. | Yes, on every release. |
| `data/terms.json` | Academic calendar: terms, dates, holidays, breaks. | Yes. Takes effect on the site without a rebuild. |
| `data/catalog.json` | Course catalog: codes, titles, credits, hours, descriptions, programs. | Yes, usually regenerated with `tools/parse_catalog.py`. Takes effect without a rebuild. |
| `data/templates/` | Optional replacements for the five syllabus templates, listed in `data/templates/index.json`. | Through `tools/prep_templates.py --override`. |
| `src/` | Source code (see below). | Yes, then rebuild. |
| `assets/` | Built-in syllabus templates (tokenized), the IMM logo, and JSZip. | Through `tools/prep_templates.py`. |
| `build.py` | Builds `index.html`. | Rarely. |
| `tools/` | `parse_catalog.py` (catalog text → `data/catalog.json`) and `prep_templates.py` (approved .docx → tokenized template). | Rarely. |
| `tests/` | Browser tests (Playwright). | When features change. |
| `CHANGELOG.md` | What changed in each version. | Yes, on every release. |

### How data loading works

When the app opens from the website, it reads `data/terms.json`, `data/catalog.json`, `data/templates/index.json`, and `version.json`. Each file is checked before it is used. If a file is missing, cannot be read, or fails the check, the app keeps its built-in copy and shows the problem in the page footer ("Data file problem — the built-in copy is in use: …"). The footer always says where the calendar, catalog, and templates came from.

Opened from a file on a computer (`file://`), the app uses only its built-in copies.

### Source files (`src/`)

| File | Responsibility |
|---|---|
| `core.js` | Calendar math, condensing 15 weeks into 11 or 12, contact hours, schedule, key dates, make-up sessions. |
| `prompts.js` | Every AI prompt and the reply parser (`parseAIJson`). Shared standards live in `contextBlock`. |
| `quality.js` | Source checklist, automated quality report, and "Fix with AI" revision prompts. |
| `exports.js` | Syllabus (fills the approved template), lesson plans and exam key (.docx), QTI for New Quizzes, HTML pages. |
| `canvas.js` | Canvas course package (`.imscc`). |
| `data.js` | Data-file loading and validation, version check, footer, and draft-file migration. |
| `workflow.js` | Next-step guide, copy-and-open Claude, universal paste, undo, quality and source panels. |
| `app.js` | Screens, tabs, compliance checks, review workflow, event handling. |
| `app.css`, `index.html` | Styles and the page shell (placeholders that `build.py` fills). |

## Common updates

### New academic year: update the calendar

1. Edit `data/terms.json`. Each term needs:
   - `id` (short and unique, e.g. `SP28D`), `name`, `type` (`degree` or `vocational`), `season`, `year`, `weeks` (15, 12, or 11)
   - `start` and `end` as `YYYY-MM-DD`; degree terms also have `addDrop`
   - `holidays`: a list of `{ "name", "short", "start" }`, plus `"end"` for multi-day holidays
   - `breaks`: a list of `{ "name", "start", "end" }` for whole weeks off (`[]` if none)
   - `termBreak` `{ "start", "end" }` and `next` `{ "label", "date" }` for the syllabus key-dates table
2. Change `updated` at the top of the file.
3. Upload the file to `data/` on GitHub. The live site uses it right away. Open the site and check the footer says "Calendar: data file (updated …)".
4. Optional: run `python3 build.py` and upload `index.html` so the built-in copy matches too.

Drafts that use a term you removed still open; the Course & term tab asks the instructor to choose a current term.

### New catalog

1. Save the catalog as plain text.
2. Run `python3 tools/parse_catalog.py catalog.txt data/catalog.json "IMM Catalog 2028 (updated 1-15-28)"`.
3. Spot-check several courses in `data/catalog.json` (description, credits, hours, programs). Courses with missing hours or credits show a warning in the app.
4. Upload `data/catalog.json`. The year in the source line becomes the label the app uses ("2028 catalog").

### New or revised syllabus template

1. Run `python3 tools/prep_templates.py ug_online=path/to/New_Online_Template.docx --override` (keys: `ug_online`, `ug_inperson`, `grad_online`, `grad_inperson`, `vp_inperson`). It lists the tokens it found; every key should show `FOOTER` and the same tokens as before.
2. Upload `data/templates/ug_online.docx` and `data/templates/index.json`. The site uses the new template without a rebuild.
3. Export a test syllabus and compare it with the approved template before announcing the change.
4. To make it the built-in template too, run `python3 build.py` and upload `index.html`.

The tool expects the same placeholder wording as the 2027 templates. If a revised template changes that wording, the token list will be shorter; update `tools/prep_templates.py` before using it.

### Code changes (a new release)

1. Edit files in `src/`.
2. Raise the version in `version.json` (2.0.0 → 2.0.1 for fixes, 2.1.0 for features) and add a `CHANGELOG.md` entry.
3. Run `python3 build.py`.
4. Run the tests (below).
5. Upload `index.html`, `version.json`, `CHANGELOG.md`, and the changed `src/` files.

If a release changes what a draft file contains, raise `DRAFT_SCHEMA` in `src/data.js` and add the upgrade step to `migrateDraft()`. Never remove fields there; older files must keep opening.

## Running the tests

Requirements: Python 3.10+, `pip install playwright lxml python-docx`, `python -m playwright install chromium`. The prior-syllabus PDF test also needs `npm install --prefix jsdeps pdfjs-dist@3.11.174`.

```
python3 build.py
python3 tests/test_e2e.py PSY201 SP27D online both
python3 tests/test_e2e.py FB106 WI27V inperson project
python3 tests/test_review.py
python3 tests/test_prior.py
python3 tests/test_v2.py
```

`test_e2e.py` arguments: course code, term id, `online` or `inperson`, and the final type (`exam`, `project`, or `both`). Outputs go to `tests/out/` (not committed).

## Canvas course package

The `.imscc` export follows the format Canvas uses for its own course exports, so Canvas reads its modules, pages, assignments, discussions, and assignment groups. It never includes course settings or a syllabus, so importing does not rename or reconfigure a course. Everything imports unpublished. Item identifiers come from the draft, so re-importing an updated package into the same course updates the same items. Exams stay as separate QTI files for New Quizzes item banks.

Always test an import in a sandbox course after any change to `src/canvas.js`.

## Privacy and hosting

- The repository is public (free GitHub Pages). It contains only what the public page already contains: catalog text, approved templates, and code. Never commit drafts (`*.imm.json`), student information, or credentials.
- The app sends nothing anywhere. AI prompts go to Claude only when a faculty member pastes them.
