# ChironTest2-A09 · Доопрацювати · 1 правка Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest2-A09. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Викладач просить для заняття один приклад: дві таблиці прогнозів на той самий тур, як є і з трохи послабленим активним обмеженням, щоб обговорити зміну шансів у конкретному матчі.

Що змінити: Додати умовний приклад для заняття: синтетична ліга з позначкою synthetic, один тур, дві таблиці прогнозів (базова модель і модель зі злегка послабленою межею активного обмеження), один виділений матч і питання, чому змінилася ймовірність перемоги, з прив'язкою до знаку й величини множника та до зміни сил команд. Конкретні числа визначає Хірон під час генерації прикладу або викладач.

Де: The check

Вставка англійською:

> In-class example (illustrative; a synthetic league labelled as synthetic, not any real or held-out league): the same round is forecast twice. Table A uses the fitted model; Table B uses the same data with the binding constraint's bound loosened slightly. One match is highlighted. The class explains why the win probability for that match moved between the two tables, linking the change to the sign and size of the binding constraint's multiplier and to how the two teams' fitted strengths shifted. Numbers in the example are for discussion only and are not used in grading.

**Умови:**

- Приклад потрібен викладачу для пари, щоб розмова не зупинялася на поясненні множників

**Зберегти:**

- Жива зміна обмеження на захисті й повторний показ сертифіката
- Три контрольні ліги викладач називає після дедлайну; приклад не повинен збігатися з жодною з них
- Поріг log-loss, сертифікат KKT і перевірка зі зсунутим результатом

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Ви писали: «Лігу для своєї роботи хай вибирають самі, будь ласка.»

Це вже так: студенти самі обирають дві ліги для свого набору перевірки (The eval set). Три контрольні ліги після дедлайну називаєте ви, і вони мають бути поза набором студента. Так і лишаємо, бо інакше систему не вдасться перевірити на нових даних.

У завданні: «Five past league-weeks from two leagues, each forecast only from data before that week by a tested filter, built before the first model and run on every version.»

## Підстави

- «А можна мені для пари один приклад з двома табличками прогнозів на той самий тур? Одну як є, другу — якщо трохи послабити активне обмеження. Хочу ткнути в конкретний матч і спитати, чому в них змінилися шанси на перемогу.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «The teacher makes one live change (tightens or loosens the binding constraint's bound, or adds a bound on home advantage); the student predicts the direction of the multiplier and the strengths before running, then runs and shows the certificate again.»
- «Лігу для своєї роботи хай вибирають самі, будь ласка.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «Five past league-weeks from two leagues, each forecast only from data before that week by a tested filter, built before the first model and run on every version.»
