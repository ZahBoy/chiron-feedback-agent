# ChironTest2-A09 · Доопрацювати · 2 правки Хірону

## Можна зробити зараз

Завдання ChironTest2-A09. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Один приклад на той самий тур із двома таблицями прогнозів, чинною і з трохи послабленим активним обмеженням, щоб на парі спитати про конкретний матч.

Що змінити: Додати до виходів системи порівняльну таблицю прогнозів на той самий тур із послабленою межею активного обмеження. До захисту додати крок: викладач обирає матч, студент пояснює зміну ймовірностей перемоги через множник і силу команд.

Де: The system.; The check.

Вставка англійською:

> Outputs addition: a side-by-side forecast table for the same round, one column set with the original bound and one with the binding constraint's bound slightly loosened (the amount is set in the config).
> 
> Defence addition: After the live change, the system prints the two forecast tables for the same round side by side, one with the original bound and one with the binding constraint slightly loosened. The teacher points to one match, and the student explains why its win probabilities changed, tracing the change through the multiplier and the two teams' strengths.

**Правка 2.** Викладач просить: Хай студенти самі обирають ліги для своєї роботи.

Що змінити: У розділі про набір оцінювання прямо зазначити, що дві ліги з football-data.co.uk студент обирає сам.

Де: The eval set.

Вставка англійською:

> The student chooses the two leagues from football-data.co.uk for the eval set. Five past league-weeks from two leagues, each forecast only from data before that week by a tested filter, built before the first model and run on every version.

**Умови:**

- Один приклад, той самий тур
- Обмеження послаблюють трохи; на скільки, задають у конфігу або визначає викладач на захисті, числа не вигадувати
- Матч обирає викладач
- Вибір стосується лише власної роботи студента, а не контролю

**Зберегти:**

- Наявна жива зміна з прогнозом напряму множника і повторним сертифікатом
- Критерії заліку, приховані ліги та перевірка зсунутого результату
- Три приховані ліги називає викладач після дедлайну з-поза набору студента
- Українська ліга лише як необов'язкове розширення і ніколи не прихована ліга

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- Зараз на захисті після живої зміни обмеження студент показує лише сертифікат. Додамо дві таблиці прогнозів на той самий тур, поруч: із чинною межею та з трохи послабленим активним обмеженням. Ви обираєте матч, а студент пояснює, чому змінилися шанси на перемогу, через множник і силу обох команд.
- Слова «not in the student's eval set» це лише натякають, тож прямо допишемо, що дві ліги для набору оцінювання студент обирає сам. Три контрольні ліги, як і раніше, ви називаєте після дедлайну з-поза цього набору.

## Підстави

- «А можна мені для пари один приклад з двома табличками прогнозів на той самий тур? Одну як є, другу — якщо трохи послабити активне обмеження. Хочу ткнути в конкретний матч і спитати, чому в них змінилися шанси на перемогу.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «The teacher makes one live change (tightens or loosens the binding constraint's bound, or adds a bound on home advantage); the student predicts the direction of the multiplier and the strengths before running, then runs and shows the certificate again.»
- «Лігу для своєї роботи хай вибирають самі, будь ласка.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «Five past league-weeks from two leagues, each forecast only from data before that week by a tested filter, built before the first model and run on every version.»
