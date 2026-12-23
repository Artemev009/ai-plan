# Twiglles AI — Контент-план

Статическая страница контент-плана Twiglles AI, опубликованная через GitHub Pages.

- **Сайт:** https://artemev009.github.io/ai-plan/
- **Репозиторий:** https://github.com/Artemev009/ai-plan

> **Примечание о сохранении данных:** изменения на странице сейчас сохраняются в `localStorage` браузера отдельно у каждого посетителя (общего сервера/базы данных в этой версии нет).

## Состав проекта

- `index.html` — готовая страница для публикации на GitHub Pages
- `topics.json`, `schedule.json` — данные тем и расписания
- `PLAN.md` — описание текущей версии плана
- `template.launch.html`, `update_plan.py`, `update_topics.py` — исходники и скрипты для пересборки `index.html`
- `verify_plan.py` — локальная проверка собранной страницы (Playwright)
- `assets/`, `.nojekyll`, `google_drive_webhook.gs` — статические ресурсы и вспомогательные файлы

## Как публиковать следующие обновления

1. Внесите изменения в темы/расписание в `update_topics.py` (или в нужные исходники).
2. Пересоберите страницу и данные:
   ```bash
   python update_plan.py
   ```
3. При необходимости проверьте страницу локально:
   ```bash
   python verify_plan.py
   ```
4. Зафиксируйте и отправьте изменения на GitHub (из папки репозитория):
   ```bash
   git add index.html PLAN.md topics.json schedule.json update_topics.py update_plan.py template.launch.html verify_plan.py README.md
   git commit -m "Update content plan"
   git push origin main
   ```
5. Через 1–2 минуты GitHub Pages автоматически обновит сайт по адресу https://artemev009.github.io/ai-plan/.

> Не загружайте в репозиторий токены доступа, секреты, `__pycache__`, резервные копии и служебные скриншоты (`preview-*.png`).
