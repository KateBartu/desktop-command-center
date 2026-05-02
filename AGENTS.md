# AGENTS.md

## Project
Desktop Command Center: a local Flask dashboard for improving laptop workflow.

## Current Build Strategy
Build in phases:
1. Flask local dashboard
2. Modular services with placeholder data
3. Weather API
4. Calendar API
5. Email summary
6. Reminder/task system
7. Desktop wrapper later

## Rules
- Keep the app modular.
- Do not connect real APIs until placeholder UI works.
- Do not hardcode API keys, passwords, tokens, or personal data.
- Use `.env` for secrets.
- Never commit `.env`.
- Update `CHANGELOG.md` after meaningful changes.
- Update `TASKS.md` when a task is completed.
- Prefer small, testable changes.
- Keep Windows compatibility in mind.
- The app should run with: `py app.py`.

## Coding Style
- Use descriptive variable names.
- Keep functions small.
- Add simple docstrings to Python functions.
- Avoid unnecessary complexity.

## Safety
- Email and calendar integrations should start as read-only.
- Ask before adding write/edit/delete functionality.