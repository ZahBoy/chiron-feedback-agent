# ChironTest3-A22 · Доопрацювати · 1 правка Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest3-A22. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Показати бек-каст на прикладі однієї країни: яку хвилю ховають, що записують до її відкриття і з чим потім порівнюють.

Що змінити: Після опису перевірки (2) додати умовний покроковий приклад бек-касту з умовною країною та умовними числами.

Де: The outcome and its test.

Вставка англійською:

> Worked example (illustrative: Country X and all numbers are placeholders, not a held-out choice). Suppose Country X has waves in 1990, 1999, 2008 and 2017. (1) Hide: the code drops every 2017 row before any computation. (2) Record before reveal: using 1990-2008 only, the method projects each measure to 2017 and writes to backcast/ a central value and a range (e.g. monthly attendance: central 18%, range 14-22%) with the commit hash. (3) Reveal and compare: the code then computes the observed 2017 value from the same file (e.g. 16%) and prints it next to the range, with the error (observed minus central) and whether the range covers it. Steps 1-3 are repeated for believing, belonging and practising.

**Умови:**

- Країна і хвилі в прикладі умовні й не повинні збігатися з жодною контрольною країною.

**Зберегти:**

- Поріг: діапазон бек-касту покриває спостережене значення щонайменше для двох із трьох показників.
- Вимога не допускати витоку даних з останньої хвилі.
- Порядок вибору контрольної країни викладачем після дедлайну.

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Ви писали: «За що конкретно я сьогодні поставлю бал? До 2036-го ми обоє не чекатимемо :)»

Збіг прогнозу з 2036 роком не оцінюється. Бал ставиться за три перевірки на країні, яку ви обираєте після дедлайну. Перша: ви самі перераховуєте три числа. Друга: бек-каст, тобто прогноз останньої вже відомої хвилі з попередніх. Третя: система відмовляє для країни з однією хвилею. Поріг описано в «The outcome and its test», а ще є захист 30.11 і рубрика за логом.

У завданні: «Test: Three checks, all on the deadline commit run from a clean clone on the held-out country.»

## Взяли до відома

- «Поки що не розсилаю групі.»

## Підстави

- «За що конкретно я сьогодні поставлю бал? До 2036-го ми обоє не чекатимемо :)» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «Test: Three checks, all on the deadline commit run from a clean clone on the held-out country.»
- «Можете на прикладі однієї країни буквально написати, яку хвилю він ховає, що записує до її відкриття і що потім порівнює? Якщо це вже є, просто покажіть де.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «(2) Back-cast: the system hides the latest wave, forecasts it from earlier waves, and prints the forecast range next to the observed value for each of the three measures.»
