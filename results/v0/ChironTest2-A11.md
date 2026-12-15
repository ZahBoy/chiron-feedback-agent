# ChironTest2-A11 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest2-A11. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Викладач хоче бачити просто у звіті, де продажі справді нульові, а де дані за місяць не опубліковані.

Що змінити: Додати до звіту по кожній парі регіон-пальне помісячну таблицю статусу даних: опубліковано (зокрема опублікований нуль), не опубліковано чи приховано Держстатом, поза завантаженими файлами. panel_builder має зберігати цей статус, а backcaster_reporter виводити його у звіт.

Де: The system.; The agents and prompts.; The outcome and its test.

Вставка англійською:

> Data status: for each region and fuel pair, a month-by-month table covering the fitting window and the six back-cast months that marks every sales and price cell as one of: reported (including a reported zero), not published or suppressed by Derzhstat, or outside the downloaded files, with a count for each status. Missing months are shown as missing, never as zero.

**Умови:**

- Викладач не повинен для цього заглядати в код студента.

**Зберегти:**

- Позначення прихованих клітинок у panel_builder
- Перевірки (1)–(3) і поріг проходження
- Процедура незалежної перевірки та захист

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Взяли до відома

- «Місяць підберу.»
- «З регіоном зачекайте до завтра, там у мене з квітня до липня дірка в продажах. Ще з’ясовую, що сталося.»

## Підстави

- «А я у звіті зможу відрізнити, де справді продали нуль, а де за цей місяць нічого не опублікували? Бо якщо мені для цього треба буде лізти в код кожного, то давайте одразу додамо це у звіт.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «A one-page report for a general reader (a motorist, a filling-station operator or a regional budget planner): the estimated response of sales to price with its sign and size, which constraints bind and what that means, the six-month back-cast table with both baselines, and the KKT certificate in machine-readable form.»
