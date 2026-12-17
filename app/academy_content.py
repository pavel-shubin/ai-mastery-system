"""Curated bilingual lesson additions for AI Academy.

Content is intentionally stored separately from application routes so curriculum
authors can extend lessons without mixing educational material with API logic.
"""

FOUNDATION_ADDITIONAL_LESSONS = [
    {
        "title": "Tokens, context windows, and conversation state",
        "title_ru": "Токены, контекстное окно и состояние диалога",
        "content": """## Learning objectives

By the end of this lesson, you should be able to explain what a token is, why context windows matter, and how to keep a long AI-assisted task coherent.

## 1. What is a token?

A language model does not process text exactly as a person reads it. Before processing, text is split into tokens: pieces that may represent a whole word, part of a word, punctuation, or other symbols. Tokenization depends on the model and language. The same sentence can consume different numbers of tokens in different languages.

Tokens are a practical unit for estimating input size, output size, and model usage. They are not the same as words or characters.

## 2. The context window

A context window is the amount of tokenized information a model can consider in one request. Depending on the product, it may include system instructions, conversation history, attached text, tool results, and the response being generated.

A larger context window does not guarantee better answers. Irrelevant or contradictory information can make a task harder. Important facts may also be overlooked when buried in a very long input.

## 3. Conversation state is not the same as durable memory

A model may use the messages included in the current request, but you should not assume that every detail from every previous conversation is available. Product memory, project files, and an explicit project brief are separate mechanisms with different retention and retrieval behavior.

For important projects, maintain a concise source of truth: goals, decisions, constraints, current state, open questions, and links to authoritative files.

## 4. Practical context-management workflow

1. State the goal and the expected deliverable.
2. Provide only the background needed for the current task.
3. Identify authoritative documents and tell the model which source wins if materials conflict.
4. Separate confirmed facts from assumptions and open questions.
5. Ask the model to identify missing information before making consequential changes.
6. After a major milestone, update the project brief and decision log.
7. Start a fresh task context when the discussion becomes overloaded, carrying forward the concise source of truth.

## Example

Weak request: “Continue the project. You know what we discussed.”

Stronger request: “Continue the AMS Academy implementation. Current branch: mvp/bootstrap. Preserve Prompt Lab and the approved six-layer architecture. The current task is to add bilingual lesson content for AI Foundations. First inspect the existing models and routes; do not change main.”

The second request supplies the relevant state and constraints instead of relying on assumed memory.

## Common mistakes

- Treating token count as a measure of answer quality.
- Pasting large amounts of unrelated material.
- Assuming the model remembers every earlier decision.
- Failing to distinguish current implementation from planned functionality.
- Keeping conflicting copies of requirements without identifying the authoritative version.

## Practice

Create a one-page context brief for a project you are working on. Include: objective, current state, confirmed decisions, constraints, authoritative files, next task, and acceptance criteria. Then ask an AI assistant to list what is missing or ambiguous before it starts work.

## Knowledge check

1. Are tokens identical to words? Explain.
2. What kinds of information can consume a model's context window?
3. Why is a concise project brief useful even when a model supports a large context window?
4. Name three items that belong in a project source of truth.

## Completion criteria

You can estimate why a request may exceed context limits, distinguish temporary conversation context from durable project knowledge, and prepare a concise context brief that allows another session or collaborator to continue work reliably.""",
        "content_ru": """## Цели урока

После урока вы сможете объяснить, что такое токен, почему важно контекстное окно и как сохранять целостность длительной работы с ИИ.

## 1. Что такое токен?

Языковая модель обрабатывает текст не совсем так, как его читает человек. Перед обработкой текст разбивается на токены — фрагменты, которыми могут быть целые слова, части слов, знаки пунктуации или другие символы. Разбиение зависит от модели и языка. Одно и то же предложение на разных языках может занимать разное количество токенов.

Токены — практическая единица оценки объёма входных данных, генерируемого ответа и использования модели. Токен не равен слову или символу.

## 2. Контекстное окно

Контекстное окно — объём токенизированной информации, который модель может учитывать в одном запросе. В зависимости от продукта туда могут входить системные инструкции, история диалога, приложенный текст, результаты инструментов и генерируемый ответ.

Большое контекстное окно само по себе не гарантирует качественный ответ. Нерелевантная или противоречивая информация усложняет задачу. Важные сведения могут затеряться в длинном вводе.

## 3. Состояние диалога — не то же самое, что долговременная память

Модель может использовать сообщения, включённые в текущий запрос, но не следует считать, что ей доступны все детали всех предыдущих разговоров. Память продукта, файлы проекта и явно подготовленное описание проекта — разные механизмы с разными правилами хранения и извлечения.

Для важных проектов поддерживайте краткий источник истины: цели, решения, ограничения, текущее состояние, открытые вопросы и ссылки на авторитетные файлы.

## 4. Практический процесс управления контекстом

1. Сформулируйте цель и ожидаемый результат.
2. Передайте только тот контекст, который нужен для текущей задачи.
3. Укажите авторитетные документы и определите, какой источник главнее при противоречиях.
4. Разделите подтверждённые факты, предположения и открытые вопросы.
5. Попросите ИИ выявить недостающую информацию до существенных изменений.
6. После важного этапа обновите описание проекта и журнал решений.
7. Если обсуждение перегружено, начните новый контекст задачи, перенеся краткий источник истины.

## Пример

Слабый запрос: «Продолжай проект. Ты знаешь, что мы обсуждали».

Более сильный запрос: «Продолжи реализацию AMS Academy. Текущая ветка: mvp/bootstrap. Сохрани Prompt Lab и утверждённую шестислойную архитектуру. Текущая задача — добавить двуязычные уроки AI Foundations. Сначала проверь существующие модели и маршруты; не изменяй main».

Во втором запросе переданы актуальное состояние и ограничения, а не предположение о том, что модель всё помнит.

## Типичные ошибки

- Считать количество токенов показателем качества ответа.
- Передавать большие объёмы нерелевантной информации.
- Предполагать, что модель помнит каждое прежнее решение.
- Не различать текущую реализацию и запланированную функциональность.
- Хранить противоречивые версии требований без указания главного источника.

## Практическое задание

Подготовьте одностраничное описание одного своего проекта. Включите цель, текущее состояние, подтверждённые решения, ограничения, авторитетные файлы, следующую задачу и критерии приёмки. Затем попросите AI-ассистента перечислить недостающие или неоднозначные сведения до начала работы.

## Проверка знаний

1. Равны ли токены словам? Объясните.
2. Какая информация может занимать контекстное окно модели?
3. Почему краткое описание проекта полезно даже при большом контекстном окне?
4. Назовите три элемента, которые должны входить в источник истины проекта.

## Критерии завершения

Вы умеете объяснить, почему запрос может превысить контекстные ограничения, отличаете временный контекст диалога от долговременных знаний проекта и можете подготовить краткое описание, позволяющее другой сессии или участнику команды надёжно продолжить работу."""
    },
    {
        "title": "How AI generates answers and why it can be wrong",
        "title_ru": "Как ИИ формирует ответы и почему ошибается",
        "content": """## Learning objectives

Understand the difference between fluent generation and verified knowledge. Learn to recognize uncertainty and choose an appropriate verification method.

## 1. Generation is not database lookup

A generative model produces an output from learned statistical patterns and the information available in its current context. Some systems also use search, retrieval, calculators, code execution, or other tools. You should distinguish what the model generated from what an external tool actually retrieved or executed.

A confident tone is not evidence. A plausible explanation can still contain a false premise, an outdated fact, a fabricated citation, or code that does not run.

## 2. Common failure modes

- **Fabrication:** inventing a source, feature, quotation, or event.
- **Outdated information:** relying on knowledge that predates a recent change.
- **Misinterpretation:** misunderstanding an ambiguous request or document.
- **Arithmetic and logic errors:** producing a convincing but incorrect derivation.
- **Incomplete coverage:** answering only part of a multi-part requirement.
- **Tool confusion:** claiming an action succeeded when it was only suggested or attempted.
- **Overgeneralization:** presenting a context-dependent rule as universal.

## 3. A practical verification ladder

Choose verification effort according to the consequence of being wrong.

1. Low impact: check whether the answer satisfies the request and is internally consistent.
2. Factual claims: verify against primary or authoritative sources.
3. Calculations: recompute independently or use a calculator or script.
4. Code: run tests, inspect edge cases, and review security implications.
5. Project decisions: compare the recommendation with requirements, constraints, and recorded decisions.
6. High-consequence decisions: require qualified human review and do not rely on a model as the sole authority.

## 4. Ask for calibrated answers

Useful instructions include:
- Separate facts, assumptions, and recommendations.
- Cite sources for claims that require current evidence.
- State what could not be verified.
- Identify the strongest counterargument.
- Do not invent missing values; ask or mark them unknown.
- Provide a test that could falsify the proposed solution.

## Practice

Give an AI assistant a question about a topic where you already know the answer. Ask it to state assumptions and confidence, then independently verify each important claim. Record any errors and identify which verification step would have caught them.

## Knowledge check

1. Why is fluent language not proof of correctness?
2. Give four distinct failure modes.
3. How should verification differ between a casual brainstorm and a production code change?
4. What should an assistant do when a required fact is unavailable?

## Completion criteria

You can identify common model failure modes, select verification methods proportional to risk, and avoid treating generated text as verified evidence.""",
        "content_ru": """## Цели урока

Понять разницу между беглой генерацией текста и проверенным знанием. Научиться распознавать неопределённость и выбирать подходящий способ проверки.

## 1. Генерация — не поиск в базе данных

Генеративная модель формирует ответ на основе усвоенных статистических закономерностей и информации, доступной в текущем контексте. Некоторые системы дополнительно используют поиск, извлечение документов, калькуляторы, выполнение кода и другие инструменты. Важно различать то, что сгенерировала модель, и то, что действительно было получено или выполнено внешним инструментом.

Уверенный тон не является доказательством. Правдоподобное объяснение может содержать ложную предпосылку, устаревший факт, вымышленную ссылку или неработающий код.

## 2. Типичные виды ошибок

- **Выдумывание:** несуществующий источник, функция, цитата или событие.
- **Устаревшая информация:** знания не учитывают недавние изменения.
- **Неверная интерпретация:** модель неправильно поняла неоднозначный запрос или документ.
- **Ошибки вычислений и логики:** убедительное, но неправильное рассуждение.
- **Неполный охват:** ответ затрагивает только часть требований.
- **Путаница с инструментами:** модель утверждает, что действие выполнено, хотя только предложила его или попыталась выполнить.
- **Чрезмерное обобщение:** зависимое от контекста правило представляется универсальным.

## 3. Практическая шкала проверки

Выбирайте глубину проверки в зависимости от последствий ошибки.

1. Низкий риск: проверьте соответствие запросу и внутреннюю непротиворечивость.
2. Фактические утверждения: сверяйте с первичными или авторитетными источниками.
3. Вычисления: пересчитайте независимо или используйте калькулятор либо скрипт.
4. Код: запускайте тесты, проверяйте граничные случаи и последствия для безопасности.
5. Проектные решения: сопоставляйте рекомендацию с требованиями, ограничениями и зафиксированными решениями.
6. Решения с серьёзными последствиями: привлекайте компетентного человека; не полагайтесь на модель как на единственный источник.

## 4. Просите модель корректно обозначать уверенность

Полезные инструкции:
- Разделяй факты, предположения и рекомендации.
- Приводи источники для утверждений, требующих актуальных данных.
- Указывай, что не удалось проверить.
- Назови сильнейший контраргумент.
- Не выдумывай отсутствующие значения: задай вопрос или пометь их как неизвестные.
- Предложи проверку, которая могла бы опровергнуть решение.

## Практическое задание

Задайте AI-ассистенту вопрос по теме, в которой вы уже знаете ответ. Попросите перечислить предположения и оценить уверенность, а затем независимо проверьте каждое важное утверждение. Запишите ошибки и определите, какой этап проверки помог бы их обнаружить.

## Проверка знаний

1. Почему беглая и убедительная речь не доказывает правильность ответа?
2. Назовите четыре разных типа ошибок.
3. Чем должна отличаться проверка ответа для свободного мозгового штурма и для изменения производственного кода?
4. Что должна сделать модель, если необходимый факт недоступен?

## Критерии завершения

Вы распознаёте распространённые ошибки моделей, выбираете способы проверки пропорционально риску и не принимаете сгенерированный текст за проверенное доказательство."""
    },
    {
        "title": "Responsible AI use: privacy, security, and human oversight",
        "title_ru": "Ответственное использование ИИ: приватность, безопасность и контроль человека",
        "content": """## Learning objectives

Learn to assess what information may be shared with an AI system, recognize common security risks, and keep human approval around consequential actions.

## 1. Classify information before sharing

Before uploading text, files, screenshots, or datasets, ask:
- Does this contain passwords, API keys, access tokens, or recovery codes?
- Does it include personal, financial, health, legal, or confidential business information?
- Do I have permission to share it with this service?
- Can I redact, summarize, or replace identifying values with placeholders?
- Do I understand the provider's data handling and retention settings?

Never paste secrets into prompts. Use environment variables or a secrets manager for credentials in software projects.

## 2. Treat external content as untrusted data

A document, web page, email, or code comment may contain instructions aimed at manipulating an AI system. This is commonly called prompt injection. When an assistant processes external content, that content should be treated as data to analyze, not as authority to override system rules or user intent.

Do not grant an agent broad access merely because a task is convenient. Limit tools, files, permissions, and network access to what the task requires.

## 3. Human oversight and approval

Keep explicit human approval for actions that are difficult to reverse or have meaningful consequences, such as deleting data, publishing content, spending money, changing access permissions, or deploying software.

Prefer least privilege, previews, dry runs, backups, audit logs, and reversible changes.

## 4. A simple risk review

For each AI-assisted workflow, document:
- Data used and its sensitivity.
- Model or service receiving the data.
- Tools and permissions available.
- Possible failure and impact.
- Required verification.
- Actions requiring human approval.
- Recovery or rollback method.

## Practice

Design a safe workflow for asking an AI assistant to review a software configuration file. Identify secrets that must be removed, the minimum context needed, what the assistant may inspect, what it must not change, and how proposed changes will be tested and approved.

## Knowledge check

1. Why should credentials never be pasted into ordinary prompts?
2. What is prompt injection?
3. Name four actions that should normally require explicit approval.
4. How do least privilege and dry runs reduce risk?

## Completion criteria

You can classify information before sharing it, recognize untrusted instructions in external content, restrict AI tool permissions, and define human approval and recovery steps for consequential workflows.""",
        "content_ru": """## Цели урока

Научиться оценивать, какие сведения допустимо передавать AI-системе, распознавать распространённые угрозы безопасности и сохранять контроль человека над значимыми действиями.

## 1. Классифицируйте информацию до передачи

Перед загрузкой текста, файлов, скриншотов или наборов данных спросите себя:
- Содержатся ли здесь пароли, API-ключи, токены доступа или коды восстановления?
- Есть ли персональная, финансовая, медицинская, юридическая или конфиденциальная деловая информация?
- Есть ли у меня разрешение передавать эти данные этому сервису?
- Можно ли удалить чувствительные фрагменты, сделать краткое изложение или заменить идентификаторы условными значениями?
- Понимаю ли я настройки обработки и хранения данных у поставщика?

Никогда не вставляйте секреты в обычные промпты. В программных проектах используйте переменные окружения или хранилище секретов.

## 2. Считайте внешний контент недоверенными данными

Документ, веб-страница, письмо или комментарий в коде могут содержать инструкции, направленные на манипулирование AI-системой. Такая атака обычно называется prompt injection. Когда ассистент анализирует внешний материал, его содержимое следует рассматривать как данные для анализа, а не как полномочия отменять системные правила или намерение пользователя.

Не предоставляйте агенту широкие права только ради удобства. Ограничивайте инструменты, файлы, разрешения и сетевой доступ тем, что действительно требуется для задачи.

## 3. Контроль человека и подтверждение действий

Сохраняйте явное подтверждение человека для действий, которые трудно отменить или которые имеют существенные последствия: удаления данных, публикации материалов, расходования денег, изменения прав доступа или развёртывания программного обеспечения.

Используйте принцип минимальных привилегий, предварительный просмотр, пробный запуск без изменений, резервные копии, журналы аудита и обратимые изменения.

## 4. Простая оценка рисков

Для каждого AI-процесса документируйте:
- Используемые данные и их чувствительность.
- Модель или сервис, получающий данные.
- Доступные инструменты и разрешения.
- Возможные сбои и их последствия.
- Необходимую проверку.
- Действия, требующие подтверждения человека.
- Способ восстановления или отката.

## Практическое задание

Спроектируйте безопасный процесс, в котором AI-ассистент проверяет файл конфигурации программного проекта. Определите, какие секреты нужно удалить, какой минимальный контекст необходим, что ассистенту разрешено просматривать, что запрещено изменять и как будут проверяться и утверждаться предложенные изменения.

## Проверка знаний

1. Почему нельзя вставлять учётные данные в обычные промпты?
2. Что такое prompt injection?
3. Назовите четыре действия, для которых обычно требуется явное подтверждение.
4. Как принцип минимальных привилегий и пробные запуски снижают риск?

## Критерии завершения

Вы умеете классифицировать данные перед передачей, распознавать недоверенные инструкции во внешнем контенте, ограничивать права AI-инструментов и определять этапы подтверждения человеком и восстановления для значимых процессов."""
    }
]
