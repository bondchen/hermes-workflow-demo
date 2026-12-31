# Demo application
Python 3.10+; no dependencies. Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`.
Only change the two paths specified by your task (implementation and regression test). Follow TDD: add one failing behavior test, implement, rerun. Never modify CI, AGENTS.md, other issues, Git configuration, branches or remotes. Do not commit/push; the supervisor owns publication.
Do not create background processes. Do not load unrelated sessions or write persistent agent memory.
