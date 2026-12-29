# Django Debug Lab

**32 focused drills · 3 mock projects · 121 test cases**

A customer sends valid JSON. The API replies 400. After you fix the request, saving works but the response crashes. Follow real tracebacks through small, deliberately broken Django and Django REST Framework features.

[First issue](challenges/q01/README.md) · [Mock A](mocks/mock_a/README.md) · [中文指南](README.zh-CN.md) · [AI practice rules](AI_ASSISTANT_RULES.md)

## Start a session

Python 3.12 recommended. Run from the project root. Tests use disposable SQLite databases. No server, account, API key or frontend is needed.

~~~sh
python -m venv .venv
# Windows CMD
.venv\Scripts\activate
# macOS / Linux instead: source .venv/bin/activate
python -m pip install -r requirements.txt
python practice.py 1
~~~

On Windows you can also skip activation and use `.venv\Scripts\python.exe` instead of `python` after creating the environment.

Read the issue, find the first failing assertion in test_api.py, and change only the implementation files listed in that exercise. Run the same command until green. A new failure can appear after the first fix. The shared models live in [lab/models.py](lab/models.py). Each test module supplies its own routes. Some exercises call service functions directly.

## Commands

| Command | Result |
|---|---|
| `python practice.py list` | Browse issues and local results |
| `python practice.py 3 -v` | Run drill 03 with long tracebacks |
| `python practice.py module 2` | Run each exercise in the group in a fresh process |
| `python practice.py A` | Start a mock with a self-managed timer |
| `python practice.py progress` | Show drills and mocks passed via the runner |
| `python practice.py reset 3` | Back up implementation files in .lab/backups, then restore the original bugs |
| `python -m pytest challenges/q03 -x` | Stop at the first failure without updating progress |

A fresh full run has **72 failed and 49 passed**. All 35 exercises start red. Progress is local. Editing a previously tested implementation marks it EDITED until you run it again. Reset keeps tests and other exercises intact.

## Choose an issue

| Module | ID | Difficulty | Issue |
|---|---|---|---|
| 1 | 01 | Easy | [Field Notes](challenges/q01/README.md) |
| 1 | 02 | Easy | [Access Badge](challenges/q02/README.md) |
| 1 | 03 | Easy | [Product Window](challenges/q03/README.md) |
| 1 | 04 | Medium | [Profile Card](challenges/q04/README.md) |
| 1 | 05 | Medium | [Supplier Portal](challenges/q05/README.md) |
| 2 | 06 | Easy | [Article Desk](challenges/q06/README.md) |
| 2 | 07 | Easy | [Comment Feed](challenges/q07/README.md) |
| 2 | 08 | Easy | [Guest List](challenges/q08/README.md) |
| 2 | 09 | Easy | [Release Desk](challenges/q09/README.md) |
| 2 | 10 | Medium | [Reading Panel](challenges/q10/README.md) |
| 3 | 11 | Easy | [Account Desk](challenges/q11/README.md) |
| 3 | 12 | Easy | [Member Lookup](challenges/q12/README.md) |
| 3 | 13 | Easy | [Receiving Dock](challenges/q13/README.md) |
| 3 | 14 | Easy | [Reading Archive](challenges/q14/README.md) |
| 3 | 15 | Hard | [Invite Queue](challenges/q15/README.md) |
| 4 | 16 | Medium | [Trail Catalog](challenges/q16/README.md) |
| 4 | 17 | Medium | [Dispatch Board](challenges/q17/README.md) |
| 4 | 18 | Medium | [Ledger Window](challenges/q18/README.md) |
| 4 | 19 | Easy | [Staff Directory](challenges/q19/README.md) |
| 4 | 20 | Medium | [Order History](challenges/q20/README.md) |
| 5 | 21 | Medium | [Discussion Thread](challenges/q21/README.md) |
| 5 | 22 | Medium | [Buyer Receipts](challenges/q22/README.md) |
| 5 | 23 | Hard | [Purchase Search](challenges/q23/README.md) |
| 5 | 24 | Medium | [Daily Sales](challenges/q24/README.md) |
| 5 | 25 | Hard | [Warehouse Statement](challenges/q25/README.md) |
| 6 | 26 | Medium | [Review Box](challenges/q26/README.md) |
| 6 | 27 | Medium | [Member Registration](challenges/q27/README.md) |
| 6 | 28 | Medium | [Newsstand](challenges/q28/README.md) |
| 6 | 29 | Hard | [Account Settings](challenges/q29/README.md) |
| 7 | 30 | Hard | [Credit Transfer](challenges/q30/README.md) |
| 7 | 31 | Hard | [Check-in Window](challenges/q31/README.md) |
| 7 | 32 | Medium | [Refund Receipt](challenges/q32/README.md) |
| 8 | A | Mock | [Tidepool Journal](mocks/mock_a/README.md) |
| 8 | B | Mock | [Trail Shop](mocks/mock_b/README.md) |
| 8 | C | Mock | [Studio Calendar](mocks/mock_c/README.md) |

## Practice with an assistant

Ask your editor assistant to read AI_ASSISTANT_RULES.md, then share the failing assertion and your hypothesis. The CLI runs tests locally and never sends code to an AI service. For a timed mock, allow 45–60 minutes and start with the issue brief.

[Review notes and solutions](https://github.com/zaughterCoding/Django-Debug-Lab/tree/solutions) live on a separate branch. Open it in a browser after an attempt to keep your working files intact.

Original practice material, independent of any employer or testing platform. The examples assume controlled fixtures and are intended for local study only. [MIT license](LICENSE).
