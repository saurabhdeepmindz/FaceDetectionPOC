# S70 summary (R35)
Baseline: backend 2797 passed, 2 skipped, 3 xfailed (equal to the S69 closing); Vitest 290; Playwright 66 passed + 2 known failures + 1 skipped.
Closing: backend 2841 passed, 2 skipped, 3 xfailed (44 new: flow value 6, link check 7, route 2, API 7, security 2, password refusal 11, set-password schema 8, plus others of the link folder); front end untouched in S70 (Vitest 290, Playwright as in S69).
Gates: static rules, secrets scan, structure check, bandit clean.
Note: a repair was made during S70: a ruff run with extra rules removed some `noqa` comments in 15 places of other files; they were restored as plain `# noqa: <code>` (the original reason texts are gone). The cookie security test also caught a hand-set cookie in the new route; it now goes through SessionCookiePresenter.
