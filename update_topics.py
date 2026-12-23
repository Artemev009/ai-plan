from pathlib import Path
from datetime import date, timedelta
import json, re, html as escaping

ROOT = Path(__file__).parent
topics = [
 dict(title='Что такое ИИ-агенты и чем они отличаются от ChatGPT?',
      angle='Один запрос клиента: получить текст ответа или проверить заказ через подключённые инструменты.',
      ru='Ты просишь ИИ подготовить ответ клиенту — и получаешь текст. Но кто проверит наличие товара и создаст заказ? Агентная система может выбирать следующие шаги и обращаться к подключённым инструментам. Для этого нужны права, данные и предел самостоятельности. ChatGPT — название продукта, а агент — способ организации работы: внутри ChatGPT тоже могут быть агентные возможности. Начни с одного процесса: найти заказ, проверить статус и подготовить ответ. Запись в CRM подключай после проверки на примерах. Сравнивай завершённые задачи и исправления, а не длину ответа.',
      en='An AI agent can choose steps and use connected tools to complete a task. ChatGPT is a product that can also include agentic capabilities. Start with one workflow: look up an order, check its status and draft a reply. Define permissions and review the result.',
      demo='Один запрос → текст в чате / поиск заказа / черновик ответа. Показать подключённые инструменты и точку проверки сотрудником.',
      refs=[('Anthropic · Agents', 'https://www.anthropic.com/research/building-effective-agents')]),
 dict(title='ChatGPT Skydive — как искусственный интеллект управляет компьютером?',
      angle='Живое демо одной задачи: наблюдение за экраном, действия и изменение команды по ходу работы.',
      ru='Разобрать Skydive на одной демонстрации: пользователь описывает задачу, помощник работает с интерфейсом компьютера, пользователь следит за результатом и направляет работу. Перед записью сверить доступность для аккаунта и платформы по официальной справке. Показать фактический результат, не обещать безошибочное выполнение любых задач.',
      en='Demonstrate one desktop task with Skydive: describe it, watch the interface actions and steer the result. Verify account and platform availability before recording.',
      demo='Своя запись экрана на учебных данных: исходная задача, последовательность действий и результат.',
      refs=[('OpenAI · Meet Skydive', 'https://openai.com/index/meet-skydive/'), ('OpenAI · Skydive Help', 'https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows')]),
 dict(title='Что такое локальные нейросети и зачем они нужны бизнесу?',
      angle='Обработка учебного документа на своём компьютере: где полезен локальный запуск и что проверить.',
      ru='Локальная нейросеть выполняет вычисления на твоём компьютере или сервере компании. Это может быть полезно для документов, доступа без постоянного интернета и контроля инфраструктуры. Но слово «локальная» ещё не описывает всю цепочку данных: проверь приложение, поиск, плагины и журналирование. Для первого теста возьми учебные документы и одну задачу извлечения полей. Сравни точность, скорость и расходы. Железо, лицензия модели и обслуживание — часть выбора. Оценивай решение на собственной задаче.',
      en='A local model runs on your computer or a company server. Check the entire data path, hardware requirements and model license. Compare accuracy, speed and maintenance effort on one test task.',
      demo='Схема «документ → локальная модель → поля». Реальная запись на тестовых данных; цифры добавлять после замера.',
      slides=[('LOCAL AI, EXPLAINED', 'Модель считает на твоём компьютере или сервере компании.'), ('WHERE IT HELPS', 'Документы, работа без постоянного интернета, контроль инфраструктуры.'), ('CHECK THE DATA PATH', 'Проверь, где работают приложение, поиск и плагины, куда уходят журналы.'), ('HARDWARE AND LICENSES', 'Скорость зависит от модели и оборудования. Лицензия задаёт условия использования.'), ('ONE SMALL PILOT', 'Учебные документы → одна задача извлечения полей → ручная проверка.'), ('MEASURE THE RESULT', 'Сравни точность, время и стоимость обслуживания на своей задаче.')],
      refs=[('Ollama · Documentation', 'https://docs.ollama.com/')]),
 dict(title='Что такое RAG и зачем он нужен бизнесу?',
      angle='Ответ на вопрос о доставке по актуальным правилам; показать найденный пункт и вопрос без ответа.',
      ru='Чтобы отвечать по правилам компании, ИИ сначала должен получить эти правила. RAG соединяет поиск по базе знаний и генерацию ответа: система находит подходящие фрагменты и передаёт их модели вместе с вопросом. Для старта выбери одну тему — условия доставки. Оставь действующие документы, назначь ответственного за обновления и проси ссылку на конкретный пункт. Отдельно проверь, нашла ли система нужный фрагмент и правильно ли его поняла. Если адрес вне описанной зоны, нельзя обещать доставку по аналогии. RAG помогает использовать внутренние знания, но не отменяет проверку ответов.',
      en='RAG retrieves relevant passages before AI writes an answer. Start with current delivery rules and require a source reference. Check retrieval and answer accuracy separately. If the documents do not cover the address, ask for clarification instead of inventing a promise.',
      demo='00–05: вопрос клиента о доставке. 05–18: поиск пункта в базе знаний. 18–35: ответ со ссылкой на правило. 35–50: адрес вне зоны → запрос уточнения.',
      refs=[('IBM · RAG', 'https://www.ibm.com/think/topics/retrieval-augmented-generation')]),
 dict(title='Почему искусственный интеллект выдумывает информацию, что такое галлюцинации?',
      angle='Хук: «ИИ назвал цену услуги, которой нет в прайсе». Правдоподобный ответ и проверка источника.',
      ru='ИИ уверенно назвал цену услуги, которой нет в прайсе. Звучит как готовый ответ, но это выдумка. Языковая модель может продолжить текст правдоподобной фразой, даже когда фактов для ответа не хватает. В бизнесе такой ответ легко превращается в обещание клиенту. Цена должна приходить из действующего прайса, срок — из расписания, остаток — из склада. Проси источник и открывай его: ссылка тоже может оказаться выдуманной. Добавь вопросы, на которые в документах нет ответа. Хороший результат здесь — сообщить, что данных недостаточно, и передать вопрос человеку.',
      en='AI just quoted a service missing from the price list. Language models can produce plausible text without enough supporting facts. Use current sources for prices, availability and deadlines. Open cited sources and test questions your documents cannot answer. Missing information should trigger clarification.',
      demo='Два ответа на один запрос: вымышленная цена без прайса и корректный ответ со ссылкой на действующий прайс.',
      refs=[('IBM · AI hallucinations', 'https://www.ibm.com/think/topics/ai-hallucinations')]),
 dict(title='Что такое API и как через него подключить ИИ к бизнесу?',
      angle='Цепочка «письмо клиента → извлечение полей → черновик карточки CRM»: роль каждого API.',
      ru='API — способ, которым программы обмениваются запросами и результатами по заданным правилам. Вместо ручного копирования письма приложение может отправить текст модели, получить выделенные поля и передать их в CRM. Но API модели не даёт автоматически доступ ко всем системам бизнеса: у CRM и почты свои интерфейсы и разрешения. Начни с черновика карточки, оставь ссылку на исходное письмо и проверь дубли. Неуказанный бюджет должен остаться неизвестным. Затем решай, какие случаи можно записывать автоматически. Измеряй ошибки и время ручного переноса.',
      en='An API lets programs exchange requests and results. An application can send an email to an AI model and pass extracted fields to a CRM. The model API and CRM API have separate responsibilities and permissions. Validate fields and duplicates before allowing automatic writes.',
      demo='Три блока: почта, API модели, API CRM. Учебный JSON без токенов доступа и реальных контактов.',
      refs=[('OpenAI · Function calling', 'https://developers.openai.com/api/docs/guides/function-calling')]),
 dict(title='Как устроена память искусственного интеллекта?',
      angle='Три слоя: знания модели, контекст текущей работы и сохранённые данные приложения.',
      ru='Почему ИИ помнит начало разговора, но иногда забывает важную договорённость? Под словом «память» скрываются разные механизмы. Есть знания, полученные при обучении модели. Есть контекст — информация, доступная при конкретном ответе. А приложение может отдельно сохранять заметки, предпочтения или историю и подставлять нужное позже. Это не означает, что каждая переписка меняет веса модели. Для бизнеса важно понимать, где лежат правила и как они обновляются. Проверь продолжение разговора, новый чат и изменение сохранённого правила. Поведение зависит от приложения и настроек.',
      en='AI memory can mean learned model parameters, the context for the current response, or information stored by an application and retrieved later. A chat does not necessarily change the model weights. Test behavior in the same conversation, a new chat and after updating a saved rule.',
      demo='Три контейнера: обучение / текущий контекст / внешнее хранилище. Один факт в текущем разговоре и новом чате.',
      slides=[('WHAT DOES AI REMEMBER?', '«Память» — несколько разных механизмов. Сначала разделим их.'), ('MODEL KNOWLEDGE', 'Знания из обучения находятся в параметрах модели. Разговор сам по себе не означает переобучение.'), ('WORKING CONTEXT', 'Инструкции, история, документы и результаты инструментов для текущего ответа.'), ('SAVED INFORMATION', 'Приложение может хранить заметки и предпочтения, затем возвращать их в контекст.'), ('TEST THREE CASES', 'Текущий разговор → новый чат → изменение сохранённого правила.'), ('SOURCE OF TRUTH', 'Определи хранилище правил, владельца обновлений и доступы. Проверь их перед использованием.')],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Что такое AI Skills и как расширять возможности нейросетей?',
      angle='Недельный отчёт: собрать инструкцию, шаблон и пример проверки результата.',
      ru='Снова объясняешь ИИ, как делать недельный отчёт? Собери AI Skill: пакет с инструкцией, материалами и примером результата. В приложении с поддержкой навыков помощник может применять его для подходящей задачи. Запиши входные данные, порядок действий, формат ответа и условие остановки. Если нет данных за нужный период, помощник должен уточнить период, а не дорисовать цифры. Проверь пакет на нескольких входах и назначь владельца обновлений. Скилл помогает повторять рабочий процесс, но инструменты, права доступа и проверка качества всё равно нужны.',
      en='An AI Skill packages instructions and supporting resources for a recurring task. For a weekly report, define inputs, checks, the output format and when to ask for clarification. Test several examples and assign an owner for updates. Skills still depend on the application, tools and permissions.',
      demo='00–05: повторяемый запрос. 05–18: папка SKILL.md и шаблон. 18–35: учебный отчёт. 35–50: нет периода → уточнение.',
      refs=[('Anthropic · Agent Skills', 'https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview')]),
 dict(title='Что такое Context Engineering и почему контекст важнее промпта?',
      angle='Одинаковый запрос на КП: без прайса и с действующими условиями и образцом результата.',
      ru='Можно час подбирать идеальный промпт и получить предложение со старой ценой. Если у помощника нет актуального прайса, нужных условий и примера результата, формулировка запроса не заменит эти данные. Context Engineering — работа с тем, какую информацию ИИ получает в нужный момент: инструкции, документы, историю и результаты инструментов. Собери компактный пакет для одной задачи: цель, текущие данные, ограничения и образец. Убери противоречивые версии. Затем сравни два результата на одинаковом запросе. Хороший промпт остаётся полезным, но качество рабочего контекста часто определяет, можно ли использовать ответ.',
      en='A polished prompt cannot replace an up-to-date price list. Context engineering manages the information available to AI: instructions, relevant documents, history and tool results. Provide a goal, current facts, constraints and an example. Remove conflicting versions and compare the results.',
      demo='Два черновика КП рядом. Один запрос, разные исходные данные. Подсветить цену и источник.',
      slides=[('CONTEXT > PROMPT', 'Идеальный промпт не заменит актуальный прайс и условия работы.'), ('WHAT IS CONTEXT?', 'Инструкции, документы, история диалога и результаты инструментов в момент ответа.'), ('WHY PROMPTS FAIL', 'Без свежих данных и ограничений модель заполняет пробелы догадками.'), ('COMPACT PACKAGE', 'Для одной задачи собери: цель, текущие факты, ограничения и образец результата.'), ('CLEAN SOURCES', 'Убери противоречивые версии файлов и старые прайсы до запуска.'), ('COMPARE OUTPUTS', 'Проверь два ответа на один запрос: без контекста и с рабочим пакетом данных.')],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Claude Opus 5.6 — что нового и какие возможности открываются для бизнеса?',
      angle='Официальный анонс через бизнес-задачи: документы, анализ, код и визуальная работа. Проверить один бриф.',
      ru='Взять официальный анонс Opus 5.6 от 21 декабря 2026 года и выделить изменения для работы с документами, анализом, кодом и визуальными задачами. Демонстрацию провести на одном брифе с проверяемым результатом. Отдельно указать: что заявляет Anthropic и что показал наш тест. Не выдавать бенчмарки поставщика за измеренный эффект для бизнеса.',
      en='Review the official Opus 5.6 announcement through document, analysis, coding and visual workflows. Test one business brief and separate vendor claims from observed results.',
      demo='Официальный анонс → один бриф → проверка результата. Время и правки фиксировать только после теста.',
      refs=[('Anthropic · Opus 5.6', 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6')]),
]
slots = [
    ('2026-12-28','post','P.01'),
    ('2026-12-30','post','P.02'),
    ('2026-12-31','cards','C.01'),
    ('2027-01-03','reels','R.01'),
    ('2027-01-04','post','P.03'),
    ('2027-01-06','post','P.04'),
    ('2027-01-07','cards','C.02'),
    ('2027-01-10','reels','R.02'),
    ('2027-01-12','cards','C.03'),
    ('2027-01-14','post','P.05'),
]
weeks = [
    dict(weekNum=1,label='WEEK 01 · 28 ДЕК 2026 — 3 ЯНВ 2027',posts=[]),
    dict(weekNum=2,label='WEEK 02 · 4–10 ЯНВ 2027',posts=[]),
    dict(weekNum=3,label='WEEK 03 · 11–17 ЯНВ 2027',posts=[]),
]
for i, t in enumerate(topics):
    t['number'] = i+1
    t['publishDate'] = slots[i][0]
    publish, fmt, code = slots[i]
    d = date.fromisoformat(publish)
    text = t['en']+'\n\n'+t['ru']
    if fmt == 'cards':
        text = 'КАРУСЕЛЬ · 6 СЛАЙДОВ · 3:4 · EN → RU\n\n'+'\n\n'.join(f'СЛАЙД {j}\nEN: {en}\nRU: {ru}' for j,(en,ru) in enumerate(t['slides'],1))+'\n\nCAPTION · EN → RU\n\n'+text
    elif fmt == 'reels':
        text = 'REELS · 9:16 · 45–55 СЕК\n\nРАСКАДРОВКА\n'+t['demo']+'\n\nEN-ОЗВУЧКА · КОРОТКАЯ ВЕРСИЯ\n'+t['en']+'\n\nRU-СЦЕНАРИЙ · ПОЛНАЯ ВЕРСИЯ\n'+t['ru']+'\n\nДля EN и RU сделать отдельные версии; субтитры синхронизировать с выбранной озвучкой.'
    weeks[i//4]['posts'].append(dict(id=f'user-topic-{i+1:02}',code=code,format=fmt,priority='P0' if fmt!='post' else 'P1',publishDate=publish,authorDeadline=(d-timedelta(days=3 if fmt=='reels' else 2)).isoformat(),editorDeadline=(d-timedelta(days=1)).isoformat(),title=t['title'],idea=f"Тема {i+1} из списка пользователя. "+t['angle']+' Визуал: '+t['demo'],links=[dict(label=k,url=v) for k,v in t['refs']],authorText=text,fallbackText=text+'\n\nЗАДАНИЕ\n'+t['angle']+'\n'+t['demo'],moduleOrder=['brief','author','upload'],userTopicNumber=i+1))

page = (ROOT / 'template.launch.html').read_text(encoding='utf-8')
start = page.index('    const DEFAULT_WEEKS = ')
end = page.index('    function formatLabel',start)
page = page[:start]+'    const DEFAULT_WEEKS = '+json.dumps(weeks,ensure_ascii=False,indent=2)+';\n\n'+page[end:]
page = page.replace('twiglles_minimal_weekly_plan_v5_launch_dec28', 'twiglles_minimal_weekly_plan_v7_gdoc_plan')
page = re.sub(r'const LEGACY_STORAGE_KEYS = \[[^;]+;', 'const LEGACY_STORAGE_KEYS = [];', page, count=1)
page = page.replace('11–28 января — следующий этап.', 'Все 10 тем распределены на 3 недели (28 дек — 14 янв).')
page = page.replace('<span class="micro-pill" title="Запуск', '<button type="button" class="pill-btn" id="topicsButton" onclick="openTopicsCatalog()">Все 10 тем</button>\n        <span class="micro-pill" title="Запуск',1)
items = []
for t in topics:
    status = ('Выход '+date.fromisoformat(t['publishDate']).strftime('%d.%m.%Y')) if t['publishDate'] else 'Резерв · дата пока не назначена'
    refs = ' '.join(f'<a href="{escaping.escape(url,quote=True)}" target="_blank" rel="noopener">{escaping.escape(label)} ↗</a>' for label,url in t['refs'])
    items.append(f'<li><h3>{escaping.escape(t["title"])}</h3><p class="catalog-status">{status}</p><p>{escaping.escape(t["angle"])}</p><div class="catalog-sources">{refs}</div></li>')
catalog = '<div class="modal-bg" id="topicsModal" role="dialog" aria-modal="true" aria-labelledby="topicsTitle" onclick="closeTopicsCatalog()"><div class="modal-box" onclick="event.stopPropagation()"><div class="modal-top"><div class="modal-title" id="topicsTitle">Ваш список · 10 тем</div><button type="button" class="round-btn" id="closeTopicsButton" aria-label="Закрыть список тем" onclick="closeTopicsCatalog()">✕</button></div><p>Все десять тем распределены по календарю на три недели (28 декабря 2026 — 14 января 2027).</p><ol class="topics-catalog">'+''.join(items)+'</ol></div></div>\n\n'
page = page.replace('  <!-- EMERGENCY BACKUP MODAL -->', catalog+'  <!-- EMERGENCY BACKUP MODAL -->',1)
page = page.replace('  </style>', '''
    #topicsModal .modal-box { max-width: 860px; }
    #topicsModal .modal-box > p { font-size: 12px; line-height: 1.6; }
    .topics-catalog { overflow-y: auto; padding: 2px 8px 8px 28px; min-height: 0; }
    .topics-catalog li { padding: 12px 0; border-top: 1px solid rgba(24,24,27,.1); }
    .topics-catalog h3 { font-size: 14px; line-height: 1.5; }
    .topics-catalog p { font-size: 12px; line-height: 1.6; margin-top: 6px; }
    .catalog-status { color: var(--burgundy); font-weight: 600; }
    .catalog-sources { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 7px; font-size: 11px; }
  </style>''',1)
functions = '''    function openTopicsCatalog() {
      document.getElementById('topicsModal').classList.add('open');
      document.getElementById('closeTopicsButton').focus();
    }
    function closeTopicsCatalog() {
      document.getElementById('topicsModal').classList.remove('open');
      document.getElementById('topicsButton').focus();
    }
    document.addEventListener('keydown', e => {
      const modal = document.getElementById('topicsModal');
      if (!modal.classList.contains('open')) return;
      if (e.key === 'Escape') { e.preventDefault(); closeTopicsCatalog(); }
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') e.stopImmediatePropagation();
      if (e.key === 'Tab') {
        const nodes = [...modal.querySelectorAll('button,a[href]')];
        if (e.shiftKey && document.activeElement === nodes[0]) { e.preventDefault(); nodes.at(-1).focus(); }
        else if (!e.shiftKey && document.activeElement === nodes.at(-1)) { e.preventDefault(); nodes[0].focus(); }
      }
    }, true);

'''
page = page.replace('    const mediaStore', functions+'    const mediaStore',1)
(ROOT/'index.html').write_text(page,encoding='utf-8')
(ROOT/'schedule.json').write_text(json.dumps(weeks,ensure_ascii=False,indent=2),encoding='utf-8')
(ROOT/'topics.json').write_text(json.dumps(topics,ensure_ascii=False,indent=2),encoding='utf-8')
lines = ['# Twiglles AI · текущая версия', '', 'Запуск: 28.12.2026–28.01.2027. Распределены все 10 тем на три недели (28.12.2026–14.01.2027) по актуальному Google Документу «Twiglles AI — контент-план».', '', '| Дата | Формат | Тема |', '|---|---|---|']
for w in weeks:
    for p in w['posts']: lines.append(f"| {p['publishDate']} | {p['format']} | {p['title']} |")
lines += ['', 'Тексты, задания, источники и резервные материалы обновлены под новый порядок и форматы. Старые localStorage v4/v5/v6 остаются архивом и не подменяют новую версию v7.', '', 'Файл: index.html. Данные: topics.json, schedule.json. Пересборка: python update_plan.py.', '', 'Опубликовано на GitHub Pages: https://artemev009.github.io/ai-plan/ (репозиторий https://github.com/Artemev009/ai-plan).']
(ROOT/'PLAN.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Updated: 10 topics across 3 weeks from Google Doc.')
