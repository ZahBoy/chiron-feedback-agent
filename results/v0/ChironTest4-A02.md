# ChironTest4-A02 · Доопрацювати · 2 правки Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest4-A02. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Дати студентам приклад кожного з двох результатів: «недостатня документація» і «числа не збігаються».

Що змінити: Ввести три вердикти на статтю (REPRODUCED, DISCREPANCY, INSUFFICIENT DOCUMENTATION) і додати по одному умовному прикладу на розбіжність і на нестачу документації. Для контрольної статті з нестачею документації, яку підтвердив викладач: перевірка 1 зараховується за правильний вердикт, перевірка 2 вимагає, щоб чистий клон дав той самий звіт про прогалину, перевірка 3 не застосовується.

Де: The outcome and its test; The system; The eval set; The held-out check

Вставка англійською:

> Each paper ends in one of three verdicts: REPRODUCED, DISCREPANCY, or INSUFFICIENT DOCUMENTATION. Illustrative examples (fictional, not drawn from any held-out paper): (a) DISCREPANCY: the paper reports d = 0.41, t(118) = 2.25. Applying the method section's exclusions to the posted CSV, the engine gets d = 0.29, t(118) = 1.59. The gap is larger than the 0.02 tolerance. When the teacher re-runs the same test on the same file and also gets 0.29, the discrepancy is confirmed, and that counts as a correct result. (b) INSUFFICIENT DOCUMENTATION: the CSV has a column 'resp_cat' coded 1-5, but the codebook says the categories are defined in a supplement that cannot be downloaded. The engine does not guess the coding. It stops before the headline test and reports the variable concerned, the missing document, and where it looked. This is neither a failed reproduction nor a discrepancy. It counts as a correct verdict once the teacher confirms that the document is unavailable.

**Правка 2.** Викладач просить: Вказати, які докази студент зберігає для кожного результату.

Що змінити: Додати перелік доказів окремо для розбіжності та для нестачі документації; прив'язати його до вихідної теки системи й до опорного набору.

Де: The system; The eval set; The hand-in

Вставка англійською:

> Evidence to save for each verdict (illustrative). DISCREPANCY: the published value copied from the paper with its page or table reference; the reproduced output file; the variable map and exclusion rules used; the seed and commit hash. INSUFFICIENT DOCUMENTATION: the missing item named (which variable, which document); the passage in the paper or codebook that points to it; every location checked (OSF page, journal supplement, author page), each with its URL and date; and the engine's gap report. No guessed or imputed values.

**Умови:**

- Викладач хоче мати змогу ставити повний бал за чесний негативний результат.
- «Недостатня документація» не є ні провалом відтворення, ні розбіжністю.
- Вердикт про нестачу документації зараховується, лише якщо викладач підтвердив, що документа справді немає.
- Не писати в завданні, скільки контрольних папок будуть неповними.
- Докази мають дати викладачеві змогу підтвердити вердикт без повторного пошуку.

**Зберегти:**

- Допуск 0.02 і повторний розрахунок викладача для розбіжностей
- Поріг 2 з 3 і три контрольні статті від викладача після дедлайну
- Заборона вигадувати дані
- Сирі рядки респондентів не потрапляють у репозиторій
- Опис перевірок 1–3

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

You wrote: “If the existing tolerance already deals with a genuine numerical discrepancy, a pointer to that paragraph will do. I do not need a new threshold.”

It does. Check 1 under 'The outcome and its test' says a gap larger than 0.02 still counts as a pass when your own re-run on the same file gives the team's number. 'The held-out check' says the same. The threshold stays as it is. We are only adding the worked example.

In the assignment: “Test: (1) Reproduction: the reproduced effect size lies within 0.02 of the published value and the test statistic within rounding, or, where it does not, the teacher's independent re-run of the same test on the same file gives the team's number, confirming a real discrepancy.”

## Взяли до відома

- «I can prepare two complete input folders and one deliberately incomplete one.»

## Підстави

- «Please give the student an example of each outcome» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «No invented data to fill gaps when a variable is missing; the engine reports the gap instead»
- «say what evidence should be saved» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «A pass on each: the re-run lands within tolerance or the discrepancy is explained with the number, the curve runs with a fixed seed, and the critic has approved every specification.»
- «If the existing tolerance already deals with a genuine numerical discrepancy, a pointer to that paragraph will do. I do not need a new threshold.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «Test: (1) Reproduction: the reproduced effect size lies within 0.02 of the published value and the test statistic within rounding, or, where it does not, the teacher's independent re-run of the same test on the same file gives the team's number, confirming a real discrepancy.»
