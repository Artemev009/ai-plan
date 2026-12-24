from pathlib import Path
from datetime import date, timedelta
import json, re, html as escaping

ROOT = Path(__file__).parent
topics = [
 dict(title='Что такое ИИ-агенты и чем они отличаются от ChatGPT?',
      angle='Стиль Textura: контраст «две компании с одним ChatGPT», короткие ритмичные абзацы, разница между чатом-советчиком и агентом-исполнителем.',
      ru='''Дайте двум компаниям один и тот же ChatGPT.

Первая будет бесконечно переписываться с ним ради красивых текстов.
Вторая закроет с его помощью десятки рабочих задач каждый день.

Одна и та же модель. Разный способ работы.

ChatGPT — это собеседник. Он отлично даёт советы.
ИИ-агент — это исполнитель. Он доводит задачу до результата.

Представьте, что клиент пишет в поддержку: «Где мой заказ?»
Обычный чат составит вежливый ответ — но вам всё равно придётся идти в базу, проверять доставку и обновлять статус руками.
Агент работает иначе. Он получает цель, разбивает её на шаги, сам заходит в нужные сервисы и приносит готовый итог человеку на проверку.

Разница держится на трёх вещах:
Цель.
План шагов.
Подключённые инструменты.

Когда всё это работает вместе, ИИ перестаёт быть окном для переписки.
Поддержка сама проверяет заказы. Продажи получают чистый черновик заявки в CRM без дублей. Команда вечером видит готовую сводку незакрытых задач.

Для первого запуска хватит одного повторяющегося процесса, ограниченных прав и финального подтверждения от сотрудника.

Потому что настоящая ценность ИИ — не в том, как красиво он отвечает.
А в том, сколько задач он закрывает сам.''',
      en='Give two companies the exact same ChatGPT. One uses it to chat for polite drafts. The other closes dozens of real tasks every day. Same model—different way of working. Chat gives advice; an AI agent completes the job using three things: a goal, a plan, and connected tools. Start with one repeatable workflow, limited permissions, and a human check at the end. Because the real value of AI isn’t how well it answers. It’s how much work it finishes.',
      demo='Контраст на одном запросе клиента («Где мой заказ?»): слева вежливый текст в обычном чате, справа цепочка действий агента (база → статус доставки → черновик ответа на финальную проверку человеку).',
      refs=[('Anthropic · Agents', 'https://www.anthropic.com/research/building-effective-agents')]),
 dict(title='ChatGPT Skydive — как искусственный интеллект управляет компьютером?',
      angle='Стиль Textura: контраст «совет в чате vs действие на экране», короткие ритмичные абзацы, три принципа (экран, действие, контроль).',
      ru='''Десятки вкладок, писем и таблиц каждый день.
Так почему большую часть рабочего времени мы всё ещё тратим на ручные клики?

Долгое время нейросеть жила строго внутри окна чата.
Она могла подсказать, куда нажать — но нажимать всё равно приходилось вам.

ChatGPT Skydive убирает эту границу.

Представьте, что рядом с вами сидит ассистент и смотрит на тот же экран.
Вам не нужно писать код или настраивать сложные связки между сервисами.
Вы описываете задачу обычными словами — и видите, как курсор сам открывает программы, переносит данные и заполняет поля.

Всё держится на трёх принципах:
Экран.
Действие.
Контроль.

Вы наблюдаете каждый шаг в реальном времени и можете скорректировать курс в любой момент. А на критичных шагах помощник сам останавливается и ждёт вашего подтверждения.

Когда это включается в работу, исчезает самая утомительная рутина: перенос данных из писем в отчёт, сбор информации с открытых страниц, раскладка файлов и сборка черновиков в привычных программах.

Перед запуском достаточно проверить доступность Skydive для вашего аккаунта и системы и протестировать его на одной понятной задаче с учебными файлами.

Потому что следующий шаг автоматизации — не ещё один чат с советами.
А интерфейс, который начинает работать за вас.''',
      en='Dozens of tabs, emails, and spreadsheets every day—so why are we still spending hours clicking manually? ChatGPT Skydive moves AI beyond the chat box to work directly on your screen. Three principles: screen, action, control. You describe the task, watch every step, steer anytime, and approve critical moves. Verify availability and test on one safe workflow first. Because the next step in automation isn’t another chat with advice. It’s an interface that works for you.',
      demo='Живая запись экрана на учебных данных: курсор сам открывает таблицы и переносит поля → короткая пауза на подтверждение шага → готовый отчёт.',
      refs=[('OpenAI · Meet Skydive', 'https://openai.com/index/meet-skydive/'), ('OpenAI · Skydive Help', 'https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows')]),
 dict(title='Что такое локальные нейросети и зачем они нужны бизнесу?',
      angle='Стиль Textura: спокойный разбор барьера конфиденциальности, аналогия закрытого кабинета, три проверки (цепочка данных, железо, лицензия).',
      ru='''Почти каждый серьёзный разговор об ИИ в компании упирается в одну фразу:
«Наши договоры нельзя отправлять в облако».

Именно для этого существуют локальные нейросети.

Представьте простую разницу.
Облачный ИИ — это внешний консультант, которому вы пересылаете файлы по почте.
Локальная модель — это специалист в вашем закрытом кабинете. Модель крутится прямо на вашем компьютере или сервере компании, и документы не покидают ваш контур.

Но само слово «локальная» — не волшебная печать безопасности.

Взрослый подход держится на трёх проверках:
Вся цепочка данных — приложение, поиск, плагины и журналы.
Реальная стоимость железа и поддержки.
Лицензия самой модели.

Когда эти три вещи сходятся, локальный запуск даёт бизнесу то, чего не хватает облаку: спокойный разбор закрытых договоров, работу без стабильного интернета и чистый внутренний пилот.

Начинать просто: взять учебный пакет документов, запустить модель на одной задаче и честно замерить точность, скорость и стоимость владения.

Потому что для бизнеса безопасность — это не ограничение для ИИ.
Это условие, при котором им вообще начинают пользоваться.''',
      en='Almost every serious AI talk hits the same wall: “We can’t send contracts to the cloud.” Local AI runs directly on your own computer or company server—like a specialist in a closed room instead of emailing files outside. Still verify three things: the full data chain (app, search, plugins, logs), hardware cost, and license. Pilot one document task first. Because for business, security isn’t a barrier to AI—it’s the condition that makes AI usable.',
      demo='Минималистичная editorial-карусель (6 слайдов, 3:4): барьер конфиденциальности → аналогия «облако vs закрытый кабинет» → вся цепочка данных → безопасный пилот.',
      slides=[
          ('THE REAL BARRIER', '«Наши договоры нельзя отправлять в облако». На этой фразе внедрение ИИ обычно останавливается.'),
          ('WHAT LOCAL AI MEANS', 'Локальная нейросеть работает на вашем компьютере или сервере. Файлы не покидают контур компании.'),
          ('ONE SIMPLE IMAGE', 'Облако — внешний консультант по почте. Локальная модель — специалист в вашем закрытом кабинете.'),
          ('CHECK THE FULL PATH', 'Слово «локальная» — не магия. Проверяйте всю цепочку: приложение, поиск, плагины, журналы.'),
          ('WHERE IT PAYS OFF', 'Разбор закрытых договоров, извлечение реквизитов, работа без интернета и внутренние пилоты.'),
          ('START MEASURED', 'Учебный пакет документов. Одна задача. Честный замер точности, скорости и стоимости железа.')
      ],
      refs=[('Ollama · Documentation', 'https://docs.ollama.com/')]),
 dict(title='Что такое RAG и зачем он нужен бизнесу?',
      angle='Стиль Textura (1-в-1 по ритму закреплённого ролика, 45 сек): острый факт + вопрос, ч/б пауза, аналогия экзамена с открытым учебником, триада (поиск, контекст, источник), сильная финальная точка.',
      ru='''[00:00–00:04 · Спикер в кадре с микрофоном, крупная типографика на фоне]
Бизнес загружает в нейросети тысячи вопросов клиентов. Так почему ответы всё равно приходится перепроверять?

[00:04–00:11 · Отъезд кадра в скруглённую рамку на чёрном фоне + карточки диалогов]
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
Потому что для бизнеса хороший ИИ — это не тот, кто звучит уверенно. А тот, кто отвечает по фактам.

---
ПОДПИСЬ К REELS (В СТИЛЕ @textura.us)

Большинство ИИ-помощников отвечают «нормально».
В этом и проблема.

«Нормально» не даёт точных цен.
«Нормально» не спасает от выдуманных условий доставки.
И «нормально» точно не вызывает доверия у клиента.

Сильный ИИ для бизнеса — это не красивая речь.
Это ответы строго по вашим актуальным документам со ссылкой на источник.

RAG — это не сложная магия.
Это способ сделать так, чтобы нейросеть говорила по фактам.''',
      en='Businesses feed thousands of client questions into AI. So why do teams still have to double-check every answer? Because standard AI answers from memory—and one wrong price breaks trust before a deal even starts. RAG is an open-book exam. Three steps: search, context, source. It pulls the live clause from your rules, cites it, and hands off to a human when data is missing. Because in business, great AI doesn’t just sound confident. It answers from facts.',
      demo='00–04: крупная типографика + спикер с микрофоном. 04–11: кадр в скруглённой рамке на чёрном + всплывающие карточки. 11–14: ч/б пауза-акцент. 14–22: киношная аналогия (открытый учебник / документ). 22–31: три слова на чёрном (Поиск / Контекст / Источник) + пример доставки со ссылкой. 31–39: адрес вне зоны → передача человеку. 39–45: спокойный крупный план и финальный тезис.',
      refs=[('IBM · RAG', 'https://www.ibm.com/think/topics/retrieval-augmented-generation')]),
 dict(title='Почему искусственный интеллект выдумывает информацию, что такое галлюцинации?',
      angle='Стиль Textura: острый контраст, аналогия уверенного стажёра, короткие ритмичные абзацы и три чётких правила защиты.',
      ru='''Нейросеть может назвать клиенту цену услуги, которой вообще нет в вашем прайсе.
И напишет это так спокойно и грамотно, что в ответ поверит даже менеджер.

В мире ИИ это называется галлюцинацией.

Причина не в поломке и не в злом умысле.
Языковая модель не сверяет факты по базе. Она просто подбирает текст, который звучит максимально правдоподобно.

Представьте очень способного стажёра на первой неделе работы.
Ему задают сложный вопрос, а под рукой нет прайса.
Вместо того чтобы сказать «я не знаю», он вежливо и уверенно додумывает ответ — лишь бы не молчать.

Именно так в бизнесе появляются самые дорогие ошибки:
Выдуманная скидка, потому что свежий прайс не попал в запрос.
Ссылка на несуществующий пункт договора.
Уверенное «товар в наличии» без проверки склада.

Защита держится на трёх правилах:
Живой источник для любых цифр и сроков.
Открытие каждой ссылки перед отправкой.
Прямое разрешение модели сказать «данных не хватает» и позвать человека.

Когда эти правила вшиты в процесс, вы перестаёте бояться ошибок модели и начинаете управлять её точностью.

Потому что в бизнесе честное «уточню» всегда стоит дороже красивой догадки.''',
      en='AI can quote a price that doesn’t exist in your price list—and sound so polished even your team believes it. That’s a hallucination: models predict plausible words, not verified truth, like a sharp intern afraid to say “I don’t know.” Protection rests on three rules: live sources, link checks, and explicit permission to stop and ask a human. Because in business, an honest “let me check” is always worth more than a confident guess.',
      demo='Два экрана рядом на чистом фоне: слева уверенный выдуманный ответ без прайса, справа — точный ответ со ссылкой на действующий документ и строкой «данных нет → уточнить у менеджера».',
      refs=[('IBM · AI hallucinations', 'https://www.ibm.com/think/topics/ai-hallucinations')]),
 dict(title='Что такое API и как через него подключить ИИ к бизнесу?',
      angle='Стиль Textura: ритмичный контраст ручного копипаста, аналогия официанта, чёткое разделение прав доступа и старт с черновиков.',
      ru='''Скопировать письмо.
Вставить в чат.
Забрать ответ.
Перенести в CRM.

Почему в 2026 году люди всё ещё работают курьерами между собственными программами?

На одной заявке это кажется мелочью. На потоке — незаметно съедает часы команды каждый день. API убирает саму необходимость перекладывать данные руками.

Представьте ресторан.
Вы не заходите на кухню объяснять повару рецепт — вы передаёте заказ официанту, а он приносит готовое блюдо к столу.
API — это такой же «официант» между сервисами. Почта напрямую отправляет текст в нейросеть, получает выделенные поля и передаёт их дальше в CRM.

Важный нюанс: подключение API нейросети не даёт ей автоматического доступа ко всей компании.
Свой интерфейс у почты. Свой у модели. Свой у CRM. И у каждого — отдельные права.

Когда программы начинают общаться напрямую, меняется сам ритм бизнеса:
Письмо само превращается в черновик карточки CRM со ссылкой на оригинал.
Входящие заявки сортируются по срочности.
Отзывы сами собираются в таблицу с повторяющимися проблемами.

Начинать лучше не с полной автозаписи в базу, а с черновиков и проверки дублей.

Потому что настоящая интеграция ИИ начинается в тот момент, когда исчезает кнопка «скопировать и вставить».''',
      en='Copy an email. Paste into chat. Copy the reply. Paste into CRM. Why are teams still acting as couriers between their own tools? API works like a waiter between apps—your inbox sends text to the model, receives structured fields, and builds a CRM draft directly, with separate permissions for each system. Start with drafts and duplicate checks. Because real AI integration begins the moment copy-paste disappears.',
      demo='Чистая editorial-схема из трёх блоков: Почта → API модели (выделение полей) → API CRM (черновик карточки). Учебный пример без ключей и реальных контактов.',
      refs=[('OpenAI · Function calling', 'https://developers.openai.com/api/docs/guides/function-calling')]),
 dict(title='Как устроена память искусственного интеллекта?',
      angle='Стиль Textura: разбор мифа о единой памяти, офисная метафора трёх слоёв (знания, контекст, хранилище) и правило одного источника правды.',
      ru='''В одном чате нейросеть понимает ваш бизнес с полуслова.
Открываете новый — и она снова задаёт базовые вопросы.

Это не сбой.
У ИИ нет одной «памяти». Там три совершенно разных слоя.

Представьте обычный офис:
Образование сотрудника — это знания модели из обучения. Обычная переписка их не меняет.
Бумаги на рабочем столе прямо сейчас — это текущий контекст чата и прикреплённые файлы. Закрыли чат — стол пуст.
Папка с регламентами в шкафу — это внешнее хранилище приложения, откуда правила сами подтягиваются в новые диалоги.

Знания. Контекст. Хранилище.

Когда команда понимает разницу между этими тремя уровнями, исчезает хаос. Если поменялся прайс или стандарт, его обновляют в хранилище, а не надеются, что модель «запомнила из прошлой переписки».

Перед тем как строить процессы на памяти ИИ, проведите короткий тест: проверьте один и тот же факт в текущем чате, в новом диалоге и после правки сохранённого правила.

Потому что надёжный бизнес не строится на том, что система «вроде бы запомнила».
Он строится на одном понятном источнике правды.''',
      en='In one thread AI understands your business effortlessly; in a new chat it starts from zero. That’s because AI doesn’t have one memory—it has three separate layers: training (fixed knowledge), context (the papers on your desk right now), and storage (the rulebook pulled into new chats). Test one fact across all three. Because reliable companies don’t rely on what a tool “kind of remembers”—they build a single source of truth.',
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
      angle='Стиль Textura (1-в-1 по ритму закреплённого ролика, 45 сек): понедельничная рутина, «один промпт — совпадение, система — навык», ч/б пауза, 4 элемента SKILL.md, сильная точка.',
      ru='''[00:00–00:04 · Спикер в кадре с микрофоном, крупная типографика «КАЖДЫЙ ПОНЕДЕЛЬНИК»]
Каждый понедельник тысячи команд заново объясняют нейросети, как собрать один и тот же отчёт. Так почему промпты до сих пор приходится писать с нуля?

[00:04–00:11 · Отъезд кадра в скруглённую рамку на чёрном фоне + мелькающие окна чатов]
Потому что один удачный промпт — это совпадение. Он живёт в переписке одного человека и теряется, как только меняется задача или сотрудник.

[00:11–00:14 · Переход в чёрно-белый кадр · короткая пауза]
И именно поэтому ИИ остаётся личной игрушкой, а не системой.

[00:14–00:22 · Киношная вставка / чистый показ папки SKILL.md и шаблона]
Представьте разницу: каждый раз объяснять новому стажёру на словах — или один раз положить на стол понятную должностную инструкцию. AI Skill — это и есть такая папка для нейросети.

[00:22–00:32 · Возврат к спикеру + слова на чёрном экране: Вход · Шаги · Шаблон · Стоп-правило]
Внутри всего четыре вещи: входные данные, порядок шагов, формат ответа и стоп-правило — например, уточнить период, если цифр не хватает, а не додумывать. Как только появляется нужная задача, помощник сам подключает навык и работает по вашему стандарту.

[00:32–00:40 · Смена плана + карточки задач: отчёт, проверка КП, бриф]
Недельные отчёты, проверка коммерческих предложений, тексты в одном тоне для всей команды. Один хороший результат может быть удачей. Десять стабильных подряд — это уже система.

[00:40–00:46 · Крупный план · спокойная финальная точка]
Потому что сильный бизнес масштабирует не удачные запросы. Он масштабирует стандарты.

---
ПОДПИСЬ К REELS (В СТИЛЕ @textura.us)

Большинство команд каждый раз пишут промпты с нуля.
В этом и проблема.

Один удачный запрос — это случайность.
Он живёт в чате одного человека и исчезает, как только задача переходит другому.

AI Skills превращают случайные промпты в понятную систему.
Вход, порядок шагов, шаблон и стоп-правило — в одной папке, которую нейросеть подключает сама.

Навык — это не «длинный промпт».
Это рабочий стандарт вашей команды.''',
      en='Every Monday teams re-explain the exact same weekly report to AI. Why? Because one good prompt is luck—it lives in one person’s chat and disappears the moment the task moves. An AI Skill turns it into a real playbook: inputs, steps, output template, and a stop rule when numbers are missing. One good result can be coincidence; ten in a row is a system. Because strong companies don’t scale lucky prompts. They scale standards.',
      demo='00–04: спикер с микрофоном + крупная типографика. 04–11: кадр в скруглённой рамке на чёрном + карточки чатов. 11–14: ч/б пауза-акцент. 14–22: визуал папки SKILL.md и шаблона. 22–32: 4 слова на чёрном экране (Вход / Шаги / Шаблон / Стоп-правило) + экранный пример. 32–40: три бизнес-сценария. 40–46: крупный план и финальный тезис.',
      refs=[('Anthropic · Agent Skills', 'https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview')]),
 dict(title='Что такое Context Engineering и почему контекст важнее промпта?',
      angle='Стиль Textura: фирменный бинарный контраст («слабые данные на входе — вода на выходе»), сравнение двух специалистов на одном КП, 4 элемента пакета.',
      ru='''Люди часами ищут «идеальный промпт».
Но идеальная формулировка бесполезна, если перед нейросетью лежит старый прайс.

Проблема почти никогда не в модели.
Проблема в том, что вы положили ей на стол.

Слабые данные на входе — гладкая вода на выходе.
Точный контекст на входе — готовый рабочий документ.

Вот что такое Context Engineering: умение собрать те данные, которые нейросеть видит прямо в момент ответа.

Представьте двух сильных специалистов, которых вы просите собрать коммерческое предложение.
Одному вы даёте красивую речь на словах.
Другому — актуальные цены, ограничения и один удачный образец.
Результат предсказуем с первой строчки.

Сильный контекст состоит из четырёх вещей:
Чёткая цель задачи.
Свежие факты и цифры без старых версий.
Понятные ограничения.
Один эталонный пример результата.

Проведите простой эксперимент на одном реальном запросе: сравните «умный промпт» и чистый пакет данных. Разница видна с первого абзаца.

Потому что нейросеть работает настолько точно, насколько точно вы собрали для неё реальность.''',
      en='Teams spend hours chasing the “perfect prompt.” Yet no phrasing can save an outdated price list. Weak context in, generic fluff out. Sharp context in, a ready draft out. Context Engineering curates four things at answer time: goal, current facts, constraints, and one strong example. Compare a clever prompt against a clean data pack on one real task. Because AI is only as accurate as the reality you hand it.',
      demo='Минималистичная editorial-карусель (6 слайдов, 3:4): Context > Prompt → два результата КП рядом → 4 элемента рабочего пакета → уборка шума → быстрый тест.',
      slides=[
          ('CONTEXT > PROMPT', 'Идеальный промпт не спасёт, если перед нейросетью лежит старый прайс.'),
          ('THE REAL BOTTLENECK', 'Проблема почти никогда не в модели. Слабые данные на входе — вода на выходе.'),
          ('SAME REQUEST, TWO WORLDS', 'Без контекста — гладкий шаблон с выдуманными ценами. С пакетом данных — точный черновик КП.'),
          ('THE FOUR ELEMENTS', 'Цель задачи. Актуальные цифры. Чёткие ограничения. Один удачный образец результата.'),
          ('REMOVE THE NOISE', 'Старые версии прайсов и противоречивые файлы сбивают модель сильнее, чем короткий запрос.'),
          ('THE REAL TEST', 'Сравните два ответа на один запрос: «умный промпт» против чистого пакета данных. Разница видна сразу.')
      ],
      refs=[('Anthropic · Context engineering', 'https://www.anthropic.com/research/effective-context-engineering-for-ai-agents')]),
 dict(title='Claude Opus 5.6 — что нового и какие возможности открываются для бизнеса?',
      angle='Стиль Textura: «разница между моделями меньше, чем разница между процессами», 4 направления анонса Anthropic и честная проверка на одном реальном брифе.',
      ru='''Когда говорят про ИИ, почти всегда говорят про новые модели.
Какая умнее.
Какая быстрее.
Какая побила очередной график.

Вышла Claude Opus 5.6 — и лента снова полна рекордов. Так почему половина компаний после громких обновлений не чувствует никакой разницы в работе?

Потому что бенчмарки показывают потенциал в лаборатории — а бизнесу важен результат на собственных документах.

В официальном анонсе Anthropic сделала ставку на четыре направления:
Сложные документы.
Глубокий анализ.
Код.
Визуальные задачи.

Чтобы понять, что из этого реально усиливает вашу команду, не нужно читать десятый обзор. Возьмите один живой рабочий бриф:
— Разбор объёмного договора или регламента с выделением рисков.
— Анализ рабочей таблицы и короткие выводы для руководителя.
— Прототип, скрипт или визуальный макет по вашему описанию.

И отдельно запишите две вещи: что заявляет разработчик в анонсе, и что показал ваш собственный тест по времени и объёму ручных правок.

Потому что настоящее преимущество даёт не новая модель сама по себе — а процесс, в котором она проверена. Один живой бриф всегда ценнее десяти красивых графиков.''',
      en='When people talk about AI, they almost always talk about models—which one is smarter, faster, higher on a chart. Yet half of teams feel zero difference after a major launch. Claude Opus 5.6 focuses on four areas: complex documents, deep analysis, code, and visual work. Skip the tenth review and test it on one real brief, separating vendor benchmarks from your own measured time and edits. Because the real advantage isn’t the model alone—it’s the verified workflow. One real brief beats ten charts.',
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
page = page.replace('twiglles_minimal_weekly_plan_v5_launch_dec28', 'twiglles_minimal_weekly_plan_v13_textura_ig')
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
lines = ['# Twiglles AI · текущая версия', '', 'Запуск: 28.12.2026–28.01.2027. Распределены все 10 тем на три недели (28.12.2026–14.01.2027). Все тексты переписаны в стиле канала Textura (@textura.us / @textura.agency).', '', '| Дата | Формат | Тема |', '|---|---|---|']
for w in weeks:
    for p in w['posts']: lines.append(f"| {p['publishDate']} | {p['format']} | {p['title']} |")
lines += ['', 'Тексты, задания, источники и резервные материалы обновлены (v12). Старые localStorage не подменяют новую версию.', '', 'Файл: index.html. Данные: topics.json, schedule.json. Пересборка: python update_plan.py.', '', 'Опубликовано на GitHub Pages: https://artemev009.github.io/ai-plan/ (репозиторий https://github.com/Artemev009/ai-plan).']
(ROOT/'PLAN.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Updated: 10 topics across 3 weeks in exact Textura style (v12).')
