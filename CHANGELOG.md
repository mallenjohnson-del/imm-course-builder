# Changelog

## 2.0.0 — December 10, 2026

### Faculty workflow
- A next-step guide under the tabs shows progress (Course & term → Blueprint → Modules → Midterm & final → Quality & sources → Review → Export) and the single next action.
- "Copy next prompt & open Claude" copies the right prompt and opens Claude in one click. Every prompt box has the same button.
- "Paste an AI reply" accepts any reply and works out whether it is the blueprint, weekly modules, an exam, or a project.
- "Paste from clipboard" in every paste box.
- "Undo last import" restores the content an import replaced.
- Prompts can be edited before copying (for example, to add the instructor's own requests).

### Content quality
- Automated quality report in each section and on Review & submit. It checks measurable verbs, CLO mapping, rubric totals against points, lesson-plan minutes against the weekly target, missing readings, rubrics, deliverables, and discussions, duplicate activity titles, exam answer balance across A–D, duplicate stems and options, "all/none of the above," missing feedback and essay guidance, CLO coverage, midterm scope, and project rubric completeness.
- "Fix with AI" builds a revision prompt with the detected issues, the reviewer's comments for that section, and the current draft, then copies it and opens Claude.
- Source verification checklist: every textbook and reading, where it is used, Google Scholar / WorldCat / web search links, and "Mark confirmed." Confirming removes the AI's [VERIFY] tag. All sources must be confirmed to pass the compliance check.
- Prompts: a source counts as confirmed only if the AI checked it with web search in that conversation; added self-checks to module and exam prompts.

### Canvas integration
- New Canvas course package (.imscc): one unpublished module per week with an overview page, graded assignment (or graded discussion), and discussion; due dates at 11:59 PM Eastern; assignment groups with the blueprint weights. It does not change course settings or the syllabus. Stable identifiers, so re-importing updates rather than duplicates.

### Maintainability
- Calendar, catalog, and templates moved to data files (`data/`) that the site reads at runtime, with validation and fallback to built-in copies. Catalog and calendar labels follow the data files.
- Version number, `version.json` update banner, data-status footer.
- Draft files carry a format number; older files are upgraded when opened.
- Source split into modules; `README.md`, build script, command-line tools for the catalog and templates, and browser tests in the repository.

## 1.1.0 — December 9, 2026
- Upload a previous syllabus (.docx, .pdf, .txt, or pasted text) and choose which parts to reuse in every prompt.

## 1.0.1 — December 4, 2026
- Robust reply parser: handles notes around the JSON, [VERIFY] outside quotes, trailing commas, curly quotes, and cut-off replies.

## 1.0.0 — December 2026
- First release: catalog course picker, 2027 terms with condensing to 11 and 12 weeks, contact-hour checks, AI prompts, approved syllabus templates, lesson plans, exams (QTI), Canvas HTML pages, file-based review and approval.
