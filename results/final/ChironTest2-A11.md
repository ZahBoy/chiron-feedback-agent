# ChironTest2-A11 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest2-A11. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Щоб у звіті було видно, де продажі справді нульові, а де за місяць немає опублікованих даних, і для цього не треба було читати код.

Що змінити: Додати до звіту таблицю наявності даних по кожній парі зі статусом кожного місяця (є дані, зокрема нуль; приховано; не опубліковано) і такі самі позначки в таблиці зворотного прогнозу. panel_builder має зберігати нулі як нулі, а пропуски позначати окремо.

Де: The system.; The agents and prompts.

Вставка англійською:

> Outputs: A one-page report for a general reader (a motorist, a filling-station operator or a regional budget planner): the estimated response of sales to price with its sign and size, which constraints bind and what that means, the six-month back-cast table with both baselines, a data-availability table for the pair that marks every month as reported (including reported zero sales), suppressed, or not published, with the same marks on the months of the back-cast table, and the KKT certificate in machine-readable form.
> 
> panel_builder: Downloads and parses the Derzhstat sales and price files, aligns them by region and month, keeps reported zeros as zeros and flags suppressed or unpublished cells separately (never as zero), applies the student's deflation choice and writes a tidy panel.

**Умови:**

- Розрізнення має бути у звіті, а не лише в коді чи панелі.

**Зберегти:**

- Решта складників звіту
- Перевірки (1)–(3) і поріг заліку
- Межі застосування (36 місяців, шість місяців після відсічки)

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- Зараз у звіті цього не видно: пропуски позначає тільки panel_builder, тобто це лишається в коді. Додамо до звіту таблицю наявності даних для кожної пари: кожен місяць буде позначено як «продано нуль», «приховано» або «не опубліковано». Так само позначимо місяці в таблиці зворотного прогнозу.

## Взяли до відома

- «Місяць підберу.»
- «З регіоном зачекайте до завтра, там у мене з квітня до липня дірка в продажах. Ще з’ясовую, що сталося.»

## Підстави

- «А я у звіті зможу відрізнити, де справді продали нуль, а де за цей місяць нічого не опублікували? Бо якщо мені для цього треба буде лізти в код кожного, то давайте одразу додамо це у звіт.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «Outputs: A one-page report for a general reader (a motorist, a filling-station operator or a regional budget planner): the estimated response of sales to price with its sign and size, which constraints bind and what that means, the six-month back-cast table with both baselines, and the KKT certificate in machine-readable form.»
