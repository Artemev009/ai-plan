from pathlib import Path
from datetime import date, timedelta
import json, re, html as escaping

ROOT = Path(__file__).parent
topics = [
 dict(title='Что такое ИИ-агенты и чем они отличаются от ChatGPT?',
      angle='Один запрос клиента: получить текст ответа или проверить заказ через подключённые инструменты.',
      ru='''Клиент пишет в поддержку: «Где мой заказ?» Обычный чат с ИИ напишет вежливый ответ — но кто зайдёт в базу, проверит доставку и обновит статус?

В этом и разница между чатом и ИИ-агентом. ChatGPT — это продукт, где вы общаетесь с моделью. Агент — это способ работы, при котором у нейросети есть цель, план шагов и доступ к вашим сервисам. Чат даёт совет, агент доводит задачу до результата.

Механика простая: вы ставите задачу → агент разбивает её на шаги → сам обращается к подключённым инструментам → приносит готовый итог на проверку.

Где это уже работает в бизнесе:
— Поддержка: сам проверяет статус заказа в базе и собирает точный ответ клиенту.
— Продажи: разбирает входящую заявку, проверяет дубли и готовит черновик карточки в CRM.
— Операционка: вечером сводит незакрытые задачи и отправляет короткую сводку команде.

Для первого запуска хватит одного повторяющегося процесса с ограниченными правами и финальной проверкой сотрудником. Оценивать агента стоит не по красоте текста, а по числу реально закрытых задач.''',
      en='A client asks where their order is. A regular chat writes a polite reply, while an AI agent checks the database, verifies shipping and drafts the exact answer. Start with one repeatable workflow, set permissions and keep a human check at the end.',
      demo='Один запрос → текст в чате / поиск заказа / черновик ответа. Показать подключённые инструменты и точку проверки сотрудником.',
      refs=[('Anthropic · Agents', 'https://www.anthropic.com/research/building-effective-agents')]),
 dict(title='ChatGPT Skydive — как искусственный интеллект управляет компьютером?',
      angle='Живое демо одной задачи: наблюдение за экраном, действия и изменение команды по ходу работы.',
      ru='''Курсор двигается сам, окна переключаются, таблица заполняется — а за компьютером никого нет.

Так выглядит работа в режиме ChatGPT Skydive. Вместо того чтобы писать инструкции, нейросеть видит ваш экран и взаимодействует с интерфейсом напрямую: нажимает кнопки, открывает нужные программы и заполняет поля.

Вы описываете задачу, следите за действиями на экране и в любой момент можете скорректировать курс. На критичных шагах помощник останавливается и ждёт подтверждения.

Что удобно отдавать в такой режим:
— Перенос данных из нескольких писем и таблиц в один отчёт.
— Сбор информации с открытых страниц и раскладка файлов по папкам.
— Подготовка черновиков в привычных программах без настройки сложных интеграций.

Перед записью или внедрением проверьте доступность Skydive для вашего аккаунта и ОС, а тестировать начинайте на одной понятной задаче с учебными данными. Живой результат на экране сразу показывает, где ИИ реально экономит руки, а где пока нужен человек.''',
      en='The cursor moves, windows switch and a report fills itself in. ChatGPT Skydive lets the assistant see your desktop and act step by step while you watch and steer. Verify availability and test it on one clear task first.',
      demo='Своя запись экрана на учебных данных: исходная задача, последовательность действий и результат.',
      refs=[('OpenAI · Meet Skydive', 'https://openai.com/index/meet-skydive/'), ('OpenAI · Skydive Help', 'https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows')]),
 dict(title='Что такое локальные нейросети и зачем они нужны бизнесу?',
      angle='Обработка учебного документа на своём компьютере: где полезен локальный запуск и что проверить.',
      ru='''«Мы бы подключили ИИ, но наши договоры нельзя отправлять в облако» — эту фразу бизнес повторяет чаще всего.

Для таких задач и существуют локальные нейросети. Модель крутится прямо на вашем компьютере или сервере компании, а документы остаются внутри вашего контура.

Но слово «локальная» — не волшебная печать безопасности. Важно проверить всю цепочку: само приложение, поиск, подключённые плагины и то, куда пишутся журналы. Плюс заранее посчитать железо, лицензию модели и поддержку.

Где локальный запуск оправдан:
— Извлечение реквизитов и полей из закрытых договоров и счетов.
— Работа с базой документов в условиях нестабильного интернета.
— Внутренние пилоты без передачи клиентских данных сторонним сервисам.

Лучший способ проверить, подходит ли вам этот путь: взять учебный пакет документов, запустить модель на одной задаче и честно сравнить точность, скорость и стоимость владения.''',
      en='Many teams want AI but cannot send internal contracts to the cloud. Local models run on your own hardware or company server. Check the full data path, hardware and license, then pilot one document-extraction task.',
      demo='Схема «документ → локальная модель → поля». Реальная запись на тестовых данных; цифры добавлять после замера.',
      slides=[('LOCAL AI, EXPLAINED', 'Нейросеть работает на твоём компьютере или сервере компании — без облака.'), ('WHY BUSINESSES CARE', 'Внутренние документы, работа без интернета и контроль инфраструктуры.'), ('HOW IT WORKS', 'Открытая модель запускается на твоём железе и обрабатывает файлы внутри контура.'), ('CHECK THE FULL PATH', 'Проверь не только модель, но и приложение, поиск, плагины и журналы.'), ('REAL USE CASES', 'Разбор договоров, извлечение полей, работа с закрытой базой знаний.'), ('START WITH ONE PILOT', 'Учебные документы → одна задача → замер точности, скорости и стоимости.')],
      refs=[('Ollama · Documentation', 'https://docs.ollama.com/')]),
 dict(title='Что такое RAG и зачем он нужен бизнесу?',
      angle='Ответ на вопрос о доставке по актуальным правилам; показать найденный пункт и вопрос без ответа.',
      ru='''Как заставить нейросеть отвечать строго по вашему прайсу и правилам доставки, а не по общим советам из интернета?

Ответ — RAG. Эта технология соединяет поиск по базе знаний компании и генерацию ответа. Сначала система находит нужный абзац в ваших документах, а уже потом модель формулирует понятный ответ со ссылкой на источник.

Переобучать саму нейросеть не нужно: обновили файл в базе — ответы сразу стали актуальными.

Как это выглядит в работе:
— Клиент спрашивает про доставку — ИИ находит действующий пункт правил и отвечает со ссылкой.
— Новый сотрудник уточняет регламент возврата — нужный раздел открывается за секунду.
— Адреса нет в зоне доставки — система не обещает лишнего, а передаёт вопрос менеджеру.

Начните с одной темы, уберите старые версии документов и обязательно проверяйте отдельно поиск и сам ответ. Хороший RAG не просто красиво пишет — он всегда показывает, откуда взял факт.''',
      en='How do you make AI answer strictly from your delivery rules instead of generic web knowledge? RAG retrieves the right passages from your documents before writing an answer. Start with one clean topic and require source citations.',
      demo='00–05: вопрос клиента о доставке. 05–18: поиск пункта в базе знаний. 18–35: ответ со ссылкой на правило. 35–50: адрес вне зоны → запрос уточнения.',
      refs=[('IBM · RAG', 'https://www.ibm.com/think/topics/retrieval-augmented-generation')]),
 dict(title='Почему искусственный интеллект выдумывает информацию, что такое галлюцинации?',
      angle='Хук: «ИИ назвал цену услуги, которой нет в прайсе». Правдоподобный ответ и проверка источника.',
      ru='''Нейросеть только что уверенно назвала клиенту цену услуги, которой вообще нет в вашем прайсе.

Звучит как готовый ответ менеджера, но это выдумка — в ИИ такое называют галлюцинацией. Языковая модель не сверяет факты по базе, а достраивает наиболее правдоподобный текст. Когда данных не хватает, она легко превращает догадку в обещание.

Где бизнес чаще всего обжигается:
— Вымышленная цена или скидка, потому что актуальный прайс не попал в контекст.
— Ссылка на несуществующий пункт договора или статью.
— Уверенное «товар в наличии» без проверки реальных остатков на складе.

Защита простая и рабочая: цифры и сроки должны приходить только из действующих источников, ссылки нужно открывать, а на вопросы без ответа у модели должно быть жёсткое правило — честно сказать, что данных не хватает, и позвать человека. В бизнесе лучше уточнить, чем пообещать лишнее.''',
      en='AI just quoted a service that does not exist in your price list. Language models predict plausible text even when facts are missing. Ground answers in live sources, open cited links and tell the model to ask when data is missing.',
      demo='Два ответа на один запрос: вымышленная цена без прайса и корректный ответ со ссылкой на действующий прайс.',
      refs=[('IBM · AI hallucinations', 'https://www.ibm.com/think/topics/ai-hallucinations')]),
 dict(title='Что такое API и как через него подключить ИИ к бизнесу?',
      angle='Цепочка «письмо клиента → извлечение полей → черновик карточки CRM»: роль каждого API.',
      ru='''Скопировать письмо → вставить в чат → забрать ответ → перенести в CRM. Знакомая цепочка?

API убирает всю эту ручную перекладку. Это стандартный способ, которым программы обмениваются запросами и данными напрямую. Ваше приложение отправляет текст в модель, получает выделенные поля и передаёт их дальше — без единого копипаста.

Важный нюанс: API нейросети не даёт автоматического доступа ко всем системам компании. У почты, модели и CRM — свои интерфейсы и свои разрешения.

Три понятных сценария:
— Письмо клиента автоматически превращается в черновик карточки CRM со ссылкой на оригинал.
— Входящие заявки сортируются по срочности и уходят нужному менеджеру.
— Отзывы клиентов собираются в таблицу с выделением повторяющихся проблем.

Не спешите сразу включать автозапись в базу: начните с черновиков и проверки дублей. Когда ошибки и ручное время посчитаны, автоматизацию легко расширять дальше.''',
      en='Copy email, paste into chat, copy back into CRM—API removes that manual loop. Programs exchange structured requests directly, with separate permissions for the model API and CRM API. Start with draft cards and duplicate checks.',
      demo='Три блока: почта, API модели, API CRM. Учебный JSON без токенов доступа и реальных контактов.',
      refs=[('OpenAI · Function calling', 'https://developers.openai.com/api/docs/guides/function-calling')]),
 dict(title='Как устроена память искусственного интеллекта?',
      angle='Три слоя: знания модели, контекст текущей работы и сохранённые данные приложения.',
      ru='''В начале диалога ИИ всё помнит, а в новом чате будто видит вас впервые. Почему так?

Потому что «память» нейросети — это три разных слоя, которые часто путают:
1. Знания модели из обучения — они зафиксированы и не меняются от вашей переписки.
2. Рабочий контекст — всё, что находится прямо в текущем диалоге, файлах и результатах инструментов.
3. Внешнее хранилище приложения — заметки, правила и предпочтения, которые система сохраняет и подставляет в новые чаты.

На практике это значит простую вещь: если в компании поменялось правило, нужно обновить его в хранилище, а не надеяться, что модель «запомнила из прошлого чата».

Перед тем как строить процессы на памяти ИИ, проведите короткий тест: проверьте один и тот же факт в текущем диалоге, в новом чате и после правки сохранённого правила. Сразу станет ясно, где у вас реальный источник правды.''',
      en='Why does AI remember the start of a thread yet forget everything in a new chat? AI memory has three layers: learned model parameters, active working context and external app storage. Test all three cases to know where your rules actually live.',
      demo='Три контейнера: обучение / текущий контекст / внешнее хранилище. Один факт в текущем разговоре и новом чате.',
      slides=[('WHAT DOES AI REMEMBER?', '«Память» ИИ — это не один механизм, а три разных слоя.'), ('LAYER 1 · MODEL', 'Знания из обучения. Обычный чат не меняет веса модели.'), ('LAYER 2 · CONTEXT', 'То, что лежит на столе прямо сейчас: инструкции, история и документы.'), ('LAYER 3 · STORAGE', 'Внешняя память приложения: сохранённые правила, заметки и база знаний.'), ('CHECK 3 CASES', 'Текущий чат → новый чат → изменение сохранённого правила.'), ('RULE FOR BUSINESS', 'Назначь одно место хранения правил и ответственного за обновления.')],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Что такое AI Skills и как расширять возможности нейросетей?',
      angle='Недельный отчёт: собрать инструкцию, шаблон и пример проверки результата.',
      ru='''Каждый понедельник одно и то же: снова объяснять нейросети, как собрать недельный отчёт.

AI Skills решают эту проблему раз и навсегда. Skill — это папка с понятной инструкцией, шаблоном и примером готового результата. Когда появляется подходящая задача, помощник сам подключает нужный навык и работает по вашему стандарту.

Внутри навыка фиксируются четыре вещи: входные данные, порядок шагов, формат ответа и условие остановки — например, уточнить период, если цифр не хватает, а не дорисовывать их.

Что удобно упаковать в навыки:
— Недельные и месячные отчёты в едином формате.
— Проверку коммерческих предложений по внутреннему чек-листу.
— Подготовку брифов и текстов в одном тоне для всей команды.

Возьмите одну регулярную задачу, соберите для неё первый Skill, прогоните на 3–5 реальных примерах и назначьте владельца обновлений. Так личный промпт превращается в рабочий стандарт команды.''',
      en='Stop re-explaining your weekly report every Monday. An AI Skill packages instructions, templates and stop conditions into a reusable workflow. Test it on several real inputs and assign an owner for updates.',
      demo='00–05: повторяемый запрос. 05–18: папка SKILL.md и шаблон. 18–35: учебный отчёт. 35–50: нет периода → уточнение.',
      refs=[('Anthropic · Agent Skills', 'https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview')]),
 dict(title='Что такое Context Engineering и почему контекст важнее промпта?',
      angle='Одинаковый запрос на КП: без прайса и с действующими условиями и образцом результата.',
      ru='''Идеальный промпт не спасёт, если у нейросети перед глазами старый прайс.

Сегодня качество ответа всё чаще определяет Context Engineering — работа с тем, какие именно данные модель получает в момент запроса: инструкции, свежие документы, историю и результаты инструментов.

Один и тот же запрос на коммерческое предложение даёт два совершенно разных результата:
— Без контекста: гладкий шаблон с выдуманными ценами.
— С рабочим пакетом: точный черновик по действующим условиям и в нужном стиле.

Собрать хороший контекст проще, чем кажется:
— Чёткая цель задачи.
— Актуальные факты и цифры без противоречивых версий.
— Ограничения и один удачный образец результата.

Проведите короткий эксперимент на одном реальном запросе: сравните ответ с «красивым промптом» и ответ с чистым пакетом данных. Разница видна с первого абзаца.''',
      en='A polished prompt cannot save an outdated price list. Context engineering curates the exact instructions, current facts, constraints and examples AI sees at answer time. Compare both outputs on the same request.',
      demo='Два черновика КП рядом. Один запрос, разные исходные данные. Подсветить цену и источник.',
      slides=[('CONTEXT > PROMPT', 'Идеальный промпт не спасёт, если у ИИ нет актуального прайса и условий.'), ('WHAT IS CONTEXT?', 'Инструкции, свежие документы, история и данные инструментов в момент ответа.'), ('WHY PROMPTS FAIL', 'Без фактов и ограничений модель заполняет пробелы правдоподобными догадками.'), ('ONE COMPACT PACK', 'Цель + актуальные данные + ограничения + один образец хорошего результата.'), ('CLEAN SOURCES', 'Убери старые прайсы и противоречивые версии файлов до запуска.'), ('TEST THE DIFFERENCE', 'Один запрос, два результата: без контекста и с рабочим пакетом данных.')],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Claude Opus 5.6 — что нового и какие возможности открываются для бизнеса?',
      angle='Официальный анонс через бизнес-задачи: документы, анализ, код и визуальная работа. Проверить один бриф.',
      ru='''Вышла Claude Opus 5.6. Лента снова полна графиков и громких цифр — но что из этого реально работает в бизнесе?

В официальном анонсе Anthropic сделала ставку на четыре направления: сложную работу с документами, глубокий анализ, код и визуальные задачи. Звучит солидно, но бенчмарки поставщика никогда не заменят тест на вашем собственном брифе.

Как проверить обновление с пользой:
— Разбор объёмного договора или регламента с выделением рисков.
— Анализ рабочей таблицы и подготовка выводов для руководителя.
— Сборка прототипа, скрипта или визуального макета по одному брифу.

Главное правило простое: отдельно фиксируйте, что заявляет Anthropic, и отдельно — что показал ваш тест по времени и правкам. Один проверенный бриф даёт бизнесу больше пользы, чем десять обзоров.''',
      en='Claude Opus 5.6 is out, with big claims across documents, analysis, coding and visual work. Skip the hype: test it on one real business brief and separate vendor benchmarks from your own measured results.',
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
page = page.replace('twiglles_minimal_weekly_plan_v5_launch_dec28', 'twiglles_minimal_weekly_plan_v9_varied_texts')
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
