from pathlib import Path
from datetime import date, timedelta
import json, re, html as escaping

ROOT = Path(__file__).parent
topics = [
 dict(title='Что такое ИИ-агенты и чем они отличаются от ChatGPT?',
      angle='Стиль Textura: контраст «советник vs исполнитель» на одном заказе клиента, три опоры (цель, план, инструменты) и сильная финальная точка.',
      ru='''Большинство компаний уже пробовали ChatGPT. Так почему у большинства до сих пор ничего не автоматизировано?

Потому что чат и ИИ-агент — это принципиально разные уровни работы. ChatGPT — это собеседник, который даёт совет. ИИ-агент — это исполнитель, который доводит задачу до результата.

Представьте, что клиент спрашивает: «Где мой заказ?» Обычный чат напишет вежливый текст — но дальше всё равно придётся идти в базу, проверять доставку и обновлять статус руками. Агент работает иначе: как внимательный сотрудник, у которого есть доступ к нужным таблицам и чёткие полномочия.

Механика строится на трёх вещах: цель, пошаговый план, подключённые инструменты.

Когда всё это работает вместе, бизнес больше не тратит время на переписку с нейросетью ради красивого текста. Поддержка сама проверяет статус заказа. Продажи получают готовую карточку заявки в CRM без дублей. Команда вечером видит чистую сводку незакрытых задач. А человек остаётся там, где он действительно нужен — на финальном решении.

Для первого шага достаточно одного повторяющегося процесса и чётких границ доступа. Потому что настоящая ценность ИИ — не в том, как красиво он отвечает. А в том, сколько задач он закрывает сам.''',
      en='Most companies have tried ChatGPT. So why is almost nothing actually automated? Because chat and AI agents are different levels of work. Chat gives advice; an agent finishes the task—using three things: a goal, a step-by-step plan, and connected tools. Start with one repeatable workflow and clear permissions. Because the real value of AI isn’t how well it answers. It’s how much work it completes.',
      demo='Контраст на одном запросе клиента («Где мой заказ?»): слева вежливый текст в чате, справа цепочка действий агента (база → статус доставки → черновик ответа на финальную проверку человеку).',
      refs=[('Anthropic · Agents', 'https://www.anthropic.com/research/building-effective-agents')]),
 dict(title='ChatGPT Skydive — как искусственный интеллект управляет компьютером?',
      angle='Стиль Textura: от рутины кликов к прямому управлению интерфейсом, аналогия ассистента у вашего экрана, три принципа (экран, действие, контроль).',
      ru='''Десятки вкладок, писем и таблиц каждый день. Так почему большую часть рабочего времени мы всё ещё тратим на ручные клики?

Долгое время нейросеть жила строго внутри окна чата. Она могла подсказать, что сделать — но нажимать кнопки приходилось человеку. Режим ChatGPT Skydive меняет саму границу между советом и действием.

Представьте, что рядом с вами сидит ассистент и смотрит на тот же экран. Вы не пишете ему сложный код и не настраиваете связки между сервисами. Вы просто говорите задачу — и видите, как курсор открывает нужные программы, переносит данные и заполняет поля.

Всё держится на трёх принципах: экран, действие, контроль. Вы описываете задачу обычными словами. Наблюдаете каждый шаг в реальном времени и можете поправить курс по ходу. А перед важными решениями система сама останавливается и ждёт вашего подтверждения.

Когда это включается в работу, исчезает самая утомительная рутина: перенос цифр из писем в единый отчёт, сбор данных с открытых страниц, раскладка файлов и сборка черновиков в привычных программах без сложных интеграций. Перед запуском достаточно проверить доступность Skydive для вашего аккаунта и системы и протестировать его на одной понятной задаче с учебными файлами.

Потому что следующий шаг автоматизации — не ещё один чат с советами. А интерфейс, который начинает работать за вас.''',
      en='Dozens of tabs, emails, and spreadsheets every day—so why are we still spending hours clicking manually? ChatGPT Skydive moves AI beyond the chat box to act directly on your screen. It rests on three principles: screen, action, control. You set the task, watch every step, steer anytime, and approve critical moves. Verify availability and test it on one safe workflow first. Because the next step in automation isn’t another chat with advice. It’s an interface that works for you.',
      demo='Живая запись экрана на учебных данных: курсор сам открывает таблицы и переносит поля → короткая пауза на подтверждение шага → готовый отчёт.',
      refs=[('OpenAI · Meet Skydive', 'https://openai.com/index/meet-skydive/'), ('OpenAI · Skydive Help', 'https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows')]),
 dict(title='Что такое локальные нейросети и зачем они нужны бизнесу?',
      angle='Стиль Textura: спокойный разбор барьера конфиденциальности, аналогия закрытого кабинета, проверка всей цепочки данных и замер на одном пилоте.',
      ru='''Почти каждый серьёзный разговор об ИИ в компании упирается в один вопрос: куда уходят наши данные?

Когда речь идёт о договорах, счетах и внутренней базе, облачный сервис часто просто не подходит. Именно для этого существуют локальные нейросети.

Представьте разницу: отправить документы внешнему консультанту по почте — или посадить специалиста в собственный закрытый кабинет без выхода наружу. Локальная модель работает прямо на вашем компьютере или сервере компании, а файлы остаются внутри вашего контура.

Но слово «локальная» само по себе не решает всё. Взрослый подход строится на трёх проверках: вся цепочка данных (приложение, поиск, плагины, журналы), реальная экономика железа и лицензия модели.

Когда эти три вещи сходятся, локальный запуск даёт бизнесу то, чего не хватает облаку: спокойную работу с закрытыми документами, независимость от интернета и чистый внутренний пилот. Начать просто — с учебного пакета документов и одной задачи, чтобы честно замерить точность, скорость и стоимость владения.

Потому что для бизнеса безопасность — это не ограничение для ИИ. Это условие, при котором им вообще начинают пользоваться.''',
      en='Almost every serious AI conversation hits the same wall: where does our data go? Local AI runs directly on your hardware or company server—like having a specialist in a closed room instead of emailing files outside. Still verify the full chain: app, search, plugins, logs, hardware cost, and license. Pilot one document task first. Because for business, security isn’t a barrier to AI—it’s the condition that makes AI usable.',
      demo='Минималистичная editorial-карусель (6 слайдов, 3:4): барьер конфиденциальности → аналогия «облако vs закрытый кабинет» → вся цепочка данных → безопасный пилот.',
      slides=[
          ('THE REAL BARRIER', '«Наши договоры нельзя отправлять в облако». С этой фразы внедрение ИИ обычно останавливается.'),
          ('WHAT LOCAL AI MEANS', 'Локальная нейросеть работает прямо на вашем компьютере или сервере. Файлы не покидают контур компании.'),
          ('ONE SIMPLE IMAGE', 'Облако — внешний консультант по почте. Локальная модель — специалист в вашем закрытом кабинете.'),
          ('THE FULL CHAIN', 'Безопасность — это не одно слово «локально». Проверяйте всю цепочку: приложение, поиск, плагины, журналы.'),
          ('WHERE IT PAYS OFF', 'Разбор закрытых договоров, извлечение реквизитов, работа без стабильного интернета и внутренние пилоты.'),
          ('START MEASURED', 'Один учебный пакет документов. Одна задача. Честный замер точности, скорости и стоимости железа.')
      ],
      refs=[('Ollama · Documentation', 'https://docs.ollama.com/')]),
 dict(title='Что такое RAG и зачем он нужен бизнесу?',
      angle='Стиль Textura (1-в-1 по ритму референса, 45 сек): контраст «память vs факты», ч/б пауза, аналогия экзамена с открытой книгой, триада (поиск, контекст, источник), сильный финал.',
      ru='''[00:00–00:04 · Спикер в кадре с микрофоном, крупная типографика на фоне]
Бизнес загружает в нейросети тысячи вопросов клиентов. Так почему ответы всё равно приходится перепроверять?

[00:04–00:11 · Отъезд кадра в рамку на чёрном фоне + карточки диалогов]
Потому что обычная нейросеть отвечает по памяти. А в бизнесе память — самый ненадёжный источник. До того как клиент получит пользу, одна неверная цена уже разрушает доверие.

[00:11–00:14 · Переход в чёрно-белый кадр · короткая смысловая пауза]
И именно эта деталь решает, купят у вас или уйдут.

[00:14–00:22 · Киношная вставка-аналогия: открытый документ, выделенная строка]
Представьте экзамен. Обычный ИИ сдаёт его по памяти и додумывает то, что забыл. RAG — это тот же экзамен, но с открытым учебником на столе. Он не гадает. Он открывает нужную страницу ваших правил.

[00:22–00:31 · Возврат к спикеру + три слова на чёрном экране: Поиск · Контекст · Источник]
Работает это в три шага: поиск, контекст, источник. Клиент спрашивает про доставку — система находит действующий пункт прайса, формулирует точный ответ и показывает, откуда его взяла. Обновили файл — ответы обновились сразу. Без переобучения модели.

[00:31–00:39 · Вставка экрана: адрес вне зоны → спокойная передача менеджеру]
А если ответа в документах нет, система не обещает лишнего — она честно передаёт вопрос человеку. Когда поиск и генерация работают вместе, нейросеть перестаёт угадывать. Она начинает работать по вашим стандартам.

[00:39–00:45 · Крупный план · спокойная финальная точка]
Потому что для бизнеса хороший ИИ — это не тот, кто звучит уверенно. А тот, кто отвечает по фактам.''',
      en='Businesses feed thousands of client questions into AI. So why do teams still have to double-check every answer? Because standard AI answers from memory—and one wrong price breaks trust before a deal even starts. RAG is an open-book exam. Three steps: search, context, source. It pulls the live clause from your rules, cites it, and hands off to a human when data is missing. Because in business, great AI doesn’t just sound confident. It answers from facts.',
      demo='00–04: крупная типографика + спикер с микрофоном. 04–11: кадр в скруглённой рамке на чёрном + всплывающие карточки. 11–14: ч/б пауза-акцент. 14–22: киношная аналогия (открытый учебник / документ). 22–31: три слова на чёрном (Поиск / Контекст / Источник) + пример доставки со ссылкой. 31–39: адрес вне зоны → передача человеку. 39–45: спокойный крупный план и финальный тезис.',
      refs=[('IBM · RAG', 'https://www.ibm.com/think/topics/retrieval-augmented-generation')]),
 dict(title='Почему искусственный интеллект выдумывает информацию, что такое галлюцинации?',
      angle='Стиль Textura: спокойное объяснение природы галлюцинаций, аналогия уверенного стажёра, три правила защиты (живой источник, проверка ссылок, право на отказ).',
      ru='''Нейросеть может назвать клиенту цену услуги, которой вообще нет в вашем прайсе. И напишет это так спокойно и грамотно, что в ответ поверит даже менеджер.

В мире ИИ это называется галлюцинацией. И причина здесь не в сбое и не в злом умысле. Языковая модель не сверяет факты по базе — она просто собирает текст, который звучит наиболее правдоподобно.

Представьте очень способного стажёра на первой неделе работы. Ему задают сложный вопрос, а под рукой нет прайса. Вместо того чтобы сказать «я не знаю», он вежливо и уверенно додумывает ответ — лишь бы не молчать.

В бизнесе именно так появляются самые дорогие ошибки: выдуманная скидка, ссылка на несуществующий пункт договора, уверенное «товар в наличии» без проверки склада.

Защита строится на трёх простых правилах: живой источник, проверка ссылок, право на отказ. Все цифры должны приходить только из актуальных документов, любую ссылку нужно открывать, а в инструкции должно быть прямое правило — если данных не хватает, остановиться и позвать человека.

Когда эти три правила соблюдены, вы перестаёте бояться ошибок модели и начинаете управлять её точностью. Потому что в бизнесе честное «уточню» всегда стоит дороже красивой догадки.''',
      en='AI can quote a price that doesn’t exist in your price list—and sound so polished even your team believes it. That’s a hallucination: models predict plausible words, not verified truth, like a sharp intern afraid to say “I don’t know.” Protection comes down to three rules: live sources, link checks, and permission to stop. Because in business, an honest “let me check” is always worth more than a confident guess.',
      demo='Два экрана рядом на чистом фоне: слева уверенный выдуманный ответ без прайса, справа — точный ответ со ссылкой на действующий документ и строкой «данных нет → уточнить у менеджера».',
      refs=[('IBM · AI hallucinations', 'https://www.ibm.com/think/topics/ai-hallucinations')]),
 dict(title='Что такое API и как через него подключить ИИ к бизнесу?',
      angle='Стиль Textura: критика ручного копипаста, аналогия официанта в ресторане, разделение прав доступа и переход к черновикам без ручной перекладки.',
      ru='''Скопировать письмо. Вставить в чат. Забрать ответ. Перенести в CRM. Почему в 2026 году люди всё ещё работают курьерами между собственными программами?

Ручной копипаст кажется мелочью на одной заявке. Но на потоке он незаметно съедает часы команды каждый день. API убирает саму необходимость перекладывать данные руками.

Представьте ресторан. Вы не заходите на кухню объяснять повару рецепт — вы передаёте заказ официанту, а он приносит готовое блюдо к вашему столу. API — это такой же «официант» между сервисами. Почта напрямую передаёт текст в нейросеть, получает выделенные поля и отправляет их дальше в CRM.

Важная деталь: подключение API нейросети не открывает ей автоматический доступ ко всей компании. Всё держится на чётком разделении: свой интерфейс у почты, свой у модели, свой у CRM — и у каждого отдельные права доступа.

Когда программы начинают общаться напрямую, меняется сам ритм работы: письмо само становится черновиком карточки в CRM со ссылкой на оригинал, заявки сортируются по срочности, а отзывы собираются в таблицу с повторяющимися проблемами. Начинать лучше не с полной автозаписи в базу, а с черновиков и проверки дублей.

Потому что настоящая интеграция ИИ начинается в тот момент, когда пропадает кнопка «скопировать и вставить».''',
      en='Copy an email. Paste into chat. Copy the reply. Paste into CRM. Why are teams still acting as couriers between their own tools? API works like a waiter between apps—your inbox sends text to the model, gets structured fields back, and creates a CRM draft directly, with separate permissions for each system. Start with drafts and duplicate checks. Because real AI integration begins the moment copy-paste disappears.',
      demo='Чистая editorial-схема из трёх блоков: Почта → API модели (выделение полей) → API CRM (черновик карточки). Учебный пример без ключей и реальных контактов.',
      refs=[('OpenAI · Function calling', 'https://developers.openai.com/api/docs/guides/function-calling')]),
 dict(title='Как устроена память искусственного интеллекта?',
      angle='Стиль Textura: разбор мифа о «единой памяти», офисная аналогия трёх слоёв (знания, контекст, хранилище) и тест на единый источник правды.',
      ru='''В одном диалоге нейросеть идеально помнит тон и правила вашей компании. Открываете новый чат — и она снова задаёт базовые вопросы.

Это не сбой. Просто то, что принято называть «памятью ИИ», на самом деле состоит из трёх разных уровней.

Представьте обычный офис. Первый уровень — образование сотрудника: знания модели из обучения, которые не меняются от ваших сообщений. Второй — бумаги на рабочем столе прямо сейчас: текущий контекст чата и прикреплённые файлы. Третий — папка с регламентами в шкафу: внешнее хранилище приложения, откуда правила подтягиваются в новые диалоги.

Знания. Контекст. Хранилище. Когда команда понимает разницу между этими тремя слоями, исчезает хаос. Если поменялся прайс или стандарт, его обновляют в хранилище, а не надеются, что модель «запомнила из прошлой переписки».

Перед тем как строить процессы на памяти ИИ, проведите короткий тест: проверьте один факт в текущем чате, в новом диалоге и после правки сохранённого правила. Сразу станет ясно, где на самом деле живут стандарты компании.

Потому что надёжный бизнес не строится на том, что система «вроде бы запомнила». Он строится на одном понятном источнике правды.''',
      en='In one thread AI remembers every nuance of your business; in a new chat it starts from zero. That’s because AI doesn’t have one memory—it has three layers: training (fixed knowledge), context (the papers on your desk right now), and storage (the rulebook folder pulled into new chats). Test one fact across all three. Because reliable companies don’t rely on what a tool “kind of remembers”—they build a single source of truth.',
      demo='Минималистичная editorial-карусель (6 слайдов, 3:4): миф о памяти → 3 слоя через образ офиса (образование / рабочий стол / папка регламентов) → проверка одного факта.',
      slides=[
          ('THE MEMORY MYTH', 'В одном чате ИИ понимает вас с полуслова. В новом — будто видит впервые. Почему?'),
          ('THREE SEPARATE LAYERS', 'У нейросети нет одной «памяти». Там три разных механизма, которые постоянно путают.'),
          ('LAYER 01 · TRAINING', 'Образование модели. Базовые знания из обучения — обычная переписка их не меняет.'),
          ('LAYER 02 · CONTEXT', 'Рабочий стол. Всё, что открыто в текущем чате прямо сейчас. Закрыли чат — стол пуст.'),
          ('LAYER 03 · STORAGE', 'Папка с регламентами. Внешнее хранилище приложения, которое само подставляет правила в новые чаты.'),
          ('ONE SOURCE OF TRUTH', 'Проверьте один факт в текущем чате, в новом и после правки правила. Бизнесу нужно одно место хранения.')
      ],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Что такое AI Skills и как расширять возможности нейросетей?',
      angle='Стиль Textura (1-в-1 по ритму референса, 45 сек): понедельничная рутина промптов, ч/б акцент, аналогия должностной инструкции, 4 элемента SKILL.md, финал про стандарты.',
      ru='''[00:00–00:04 · Спикер в кадре с микрофоном, крупная типографика «КАЖДЫЙ ПОНЕДЕЛЬНИК»]
Каждый понедельник тысячи команд заново объясняют нейросети, как собрать один и тот же отчёт. Так почему промпты до сих пор приходится писать с нуля?

[00:04–00:11 · Отъезд кадра в рамку на чёрном фоне + мелькающие окна чатов]
Потому что одиночный промпт работает один раз. Он живёт в переписке одного человека — и теряется, как только меняется задача или сотрудник.

[00:11–00:14 · Переход в чёрно-белый кадр · короткая пауза]
И именно поэтому ИИ остаётся личной игрушкой, а не системой.

[00:14–00:22 · Киношная вставка / чистый показ папки SKILL.md и шаблона]
Представьте разницу: каждый раз объяснять новому стажёру на словах — или один раз положить на стол понятную должностную инструкцию. AI Skill — это и есть такая папка для нейросети.

[00:22–00:32 · Возврат к спикеру + слова на чёрном экране: Вход · Шаги · Шаблон · Стоп-правило]
Внутри всего четыре вещи: входные данные, порядок шагов, формат ответа и стоп-правило — например, уточнить период, если цифр не хватает, а не додумывать. Как только появляется нужная задача, помощник сам подключает навык и работает по вашему стандарту.

[00:32–00:40 · Смена плана + карточки задач: отчёт, проверка КП, бриф]
Недельные отчёты, проверка коммерческих предложений, тексты в одном тоне для всей команды. Когда промпт превращается в навык, качество перестаёт зависеть от настроения и памяти одного человека.

[00:40–00:46 · Крупный план · спокойная финальная точка]
Потому что сильный бизнес масштабирует не удачные запросы. Он масштабирует стандарты.''',
      en='Every Monday teams re-explain the exact same weekly report to AI. Why? Because a single prompt lives in one person’s chat and disappears the moment the task moves. An AI Skill turns that prompt into a real playbook—four pieces: inputs, steps, output template, and a stop rule when numbers are missing. When prompts become skills, quality stops depending on memory. Because strong companies don’t scale lucky prompts. They scale standards.',
      demo='00–04: спикер с микрофоном + крупная типографика. 04–11: кадр в рамке на чёрном + карточки чатов. 11–14: ч/б пауза-акцент. 14–22: визуал папки SKILL.md и шаблона. 22–32: 4 слова на чёрном экране (Вход / Шаги / Шаблон / Стоп-правило) + экранный пример. 32–40: три бизнес-сценария. 40–46: крупный план и финальный тезис.',
      refs=[('Anthropic · Agent Skills', 'https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview')]),
 dict(title='Что такое Context Engineering и почему контекст важнее промпта?',
      angle='Стиль Textura: развенчание «магических промптов», сравнение двух специалистов на одном КП, четыре элемента чистого контекста.',
      ru='''Люди часами ищут «идеальный промпт», который якобы решит любую задачу. Но идеальная формулировка бесполезна, если у нейросети перед глазами устаревший прайс и нет понимания ваших условий.

Сегодня качество работы ИИ определяет Context Engineering — то, какой именно набор данных модель получает в момент ответа: инструкции, свежие документы, ограничения и примеры.

Представьте, что вы просите двух сильных специалистов подготовить коммерческое предложение. Одному даёте красивую речь на словах, другому — актуальные цены, ограничения и один удачный образец. Результат предсказуем с первой строчки.

Сильный контекст собирается из четырёх простых вещей: цель, актуальные факты, ограничения, эталонный пример. Никаких противоречивых копий файлов и лишнего шума.

Когда эти четыре элемента на месте, отпадает необходимость писать промпты на две страницы. Обычный человеческий запрос начинает давать точный рабочий черновик в стиле вашей компании.

Потому что нейросеть работает настолько точно, насколько точно вы собрали для неё реальность.''',
      en='Teams spend hours chasing the “perfect prompt.” Yet no phrasing can save an outdated price list. Today, output quality comes from Context Engineering—what the model actually sees at answer time. Four clean pieces: goal, current facts, constraints, and one strong example. Remove conflicting files, and a plain request produces a sharp draft. Because AI is only as accurate as the reality you hand it.',
      demo='Минималистичная editorial-карусель (6 слайдов, 3:4): Context > Prompt → два результата КП рядом → 4 элемента рабочего пакета → уборка шума → быстрый тест.',
      slides=[
          ('CONTEXT > PROMPT', 'Идеальный промпт не спасёт, если перед нейросетью лежит старый прайс.'),
          ('THE SHIFT', 'Качество ответа решает не красивая формулировка, а Context Engineering — точные данные в момент запроса.'),
          ('SAME REQUEST, TWO WORLDS', 'Без контекста — гладкий шаблон с выдуманными ценами. С пакетом данных — точный черновик КП.'),
          ('THE FOUR ELEMENTS', 'Цель задачи. Актуальные цифры. Чёткие ограничения. Один удачный образец результата.'),
          ('REMOVE THE NOISE', 'Старые версии прайсов и противоречивые файлы сбивают модель сильнее, чем короткий запрос.'),
          ('THE REAL TEST', 'Сравните два ответа на один запрос: «умный промпт» против чистого пакета данных. Разница видна сразу.')
      ],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Claude Opus 5.6 — что нового и какие возможности открываются для бизнеса?',
      angle='Стиль Textura: спокойный взгляд сквозь хайп релизов, аналогия проверки инструмента в руках, 4 направления анонса и тест на одном реальном брифе.',
      ru='''Каждый громкий релиз новой нейросети выглядит одинаково: графики, рекорды и десятки восторженных обзоров. Так почему половина компаний после обновления не чувствует никакой разницы в работе?

Потому что бенчмарки разработчика показывают потенциал в лаборатории — а бизнесу важен результат на собственных документах. С выходом Claude Opus 5.6 работает ровно тот же принцип.

Покупая рабочий инструмент, никто не ограничивается цифрами в каталоге — его берут в руки и проверяют на реальной детали. С новой моделью стоит поступать точно так же.

В официальном анонсе Anthropic сделала акцент на четырёх направлениях: сложные документы, глубокий анализ, код, визуальная работа. Проверить, что из этого действительно усиливает вашу команду, можно на одном реальном брифе:
— Разбор объёмного договора или регламента с выделением рисков.
— Анализ рабочей таблицы и сборка коротких выводов для руководителя.
— Прототип, скрипт или визуальный макет по одной живой задаче.

Единственное честное правило — разделять то, что заявлено в анонсе, и то, что показал ваш собственный тест по времени и объёму ручных правок. Потому что для бизнеса один проверенный бриф всегда ценнее десяти красивых графиков.''',
      en='Every major AI launch looks the same: charts, benchmarks, and hype. So why do half of teams feel zero difference in daily work? Because lab scores aren’t your documents. Claude Opus 5.6 focuses on four areas—complex documents, deep analysis, code, and visual work. Skip the tenth review and test it on one real brief, logging time saved and manual edits. Because in business, one verified brief is always worth more than ten impressive charts.',
      demo='Схема проверки релиза: 4 направления официального анонса → 1 реальный бизнес-бриф → честная фиксация времени и правок (отдельно от бенчмарков).',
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
        text = 'REELS · 9:16 · 45 СЕК · СТИЛЬ TEXTURA\n\nРАСКАДРОВКА И ВИЗУАЛЬНЫЕ БИТЫ\n'+t['demo']+'\n\nEN-ОЗВУЧКА · КОРОТКАЯ ВЕРСИЯ\n'+t['en']+'\n\nRU-СЦЕНАРИЙ · ПОЛНАЯ ВЕРСИЯ\n'+t['ru']+'\n\nДля EN и RU сделать отдельные версии; субтитры синхронизировать с выбранной озвучкой.'
    weeks[i//4]['posts'].append(dict(id=f'user-topic-{i+1:02}',code=code,format=fmt,priority='P0' if fmt!='post' else 'P1',publishDate=publish,authorDeadline=(d-timedelta(days=3 if fmt=='reels' else 2)).isoformat(),editorDeadline=(d-timedelta(days=1)).isoformat(),title=t['title'],idea=f"Тема {i+1} из списка пользователя. "+t['angle']+' Визуал: '+t['demo'],links=[dict(label=k,url=v) for k,v in t['refs']],authorText=text,fallbackText=text+'\n\nЗАДАНИЕ\n'+t['angle']+'\n'+t['demo'],moduleOrder=['brief','author','upload'],userTopicNumber=i+1))

page = (ROOT / 'template.launch.html').read_text(encoding='utf-8')
start = page.index('    const DEFAULT_WEEKS = ')
end = page.index('    function formatLabel',start)
page = page[:start]+'    const DEFAULT_WEEKS = '+json.dumps(weeks,ensure_ascii=False,indent=2)+';\n\n'+page[end:]
page = page.replace('twiglles_minimal_weekly_plan_v5_launch_dec28', 'twiglles_minimal_weekly_plan_v11_textura_style')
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
lines = ['# Twiglles AI · текущая версия', '', 'Запуск: 28.12.2026–28.01.2027. Распределены все 10 тем на три недели (28.12.2026–14.01.2027). Все тексты переписаны в editorial-стиле канала Textura (@textura.us) с опорой на исследование Reels.', '', '| Дата | Формат | Тема |', '|---|---|---|']
for w in weeks:
    for p in w['posts']: lines.append(f"| {p['publishDate']} | {p['format']} | {p['title']} |")
lines += ['', 'Тексты, задания, источники и резервные материалы обновлены (v11). Старые localStorage не подменяют новую версию.', '', 'Файл: index.html. Данные: topics.json, schedule.json. Пересборка: python update_plan.py.', '', 'Опубликовано на GitHub Pages: https://artemev009.github.io/ai-plan/ (репозиторий https://github.com/Artemev009/ai-plan).']
(ROOT/'PLAN.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Updated: 10 topics across 3 weeks in Textura style (v11).')
