# ChironTest4-A02 · Доопрацювати · 1 правка Хірону, 2 відповіді вам

## Можна зробити зараз

Завдання ChironTest4-A02. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Показати студентам приклад результату «недостатня документація» на відміну від «числа не збігаються» і сказати, які докази зберегти.

Що змінити: Описати три результати для статті: відтворено, числа не збігаються, недостатня документація. Дати умовний приклад для двох останніх і перелік доказів для кожного в results folder.

Де: The outcome and its test.; The system.

Вставка англійською:

> **Three possible outcomes per paper.** (a) Reproduced: the effect size lies within 0.02 of the published value and the test statistic within rounding. (b) Numbers disagree: the input folder is complete, the headline test is run exactly as the paper describes, and the result falls outside tolerance; check 1 above describes how this is confirmed. (c) Insufficient documentation: the headline test cannot be run as described because something the paper relies on is unavailable, e.g. response categories, a coding scheme or an exclusion rule held in a supplement that cannot be downloaded. The engine stops at the gap and reports it; it never guesses the missing information. No specification curve is produced for that paper, and the output says why.
> 
> Illustrative example of (b): the paper reports d = 0.41, t(198) = 2.90, N = 200; applying the stated exclusions to the posted file, the engine gets d = 0.29, t(198) = 2.05, N = 200.
> Illustrative example of (c): the CSV codes item Q7 from 1 to 6; the method section says agreement was "dichotomised as described in Supplement S2"; the S2 link returns an error and S2 is not in the OSF project.
> 
> **Evidence to save in the results folder.** For (b): the comparison table with both values, the R output of the headline test, the variable map and the exclusion rules used, and N after each exclusion step. For (c): what is missing and where the paper says it is described; each link or file tried, with the date and the result (error message, or not present in the project); which variables or steps cannot be built without it; and a statement that no values were invented or guessed.

**Умови:**

- Новий поріг не потрібен; допуск 0.02 і «within rounding» не змінювати.
- Критерій заліку не переформульовувати. За ним «недостатня документація» не виконує check 1, а checks 2–3 для статті без кривої не визначені; це окреме питання викладачу.
- Викладач може підготувати повні й навмисно неповну вхідні папки; студентам цього не розкривати.

**Зберегти:**

- Pass mark і checks 1–3 у чинному формулюванні
- Повторний розрахунок викладача, що підтверджує розбіжність
- Заборона вигадувати дані замість відсутніх змінних

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

In your message: “If the existing tolerance already deals with a genuine numerical discrepancy, a pointer to that paragraph will do.”

Yes, check 1 already covers this. You'll find it in the "The outcome and its test" section. If your independent re-run on the same file gives the team's number, the discrepancy is confirmed and check 1 holds. This passage does not cover the insufficient-documentation case.

In the assignment: “Reproduction: the reproduced effect size lies within 0.02 of the published value and the test statistic within rounding, or, where it does not, the teacher's independent re-run of the same test on the same file gives the team's number, confirming a real discrepancy.”

In your message: “If the data do not support a claim, I want to be able to give full credit for finding that out.”

A confirmed discrepancy already earns credit. An insufficient-documentation paper does not. It fails check 1, and with no curve it can't meet checks 2 and 3, which the pass mark requires on all three papers. You could fix this in one of two ways: state how a documented gap counts toward the checks, or keep incomplete papers out of the three held-out papers. We haven't changed the criterion.

In the assignment: “Pass mark: Pass when check 1 holds on at least two of three held-out papers and checks 2 and 3 hold on all three.”

We are asking Chiron to change:

- We will add an "insufficient documentation" outcome to the brief, kept separate from "numbers disagree", with an illustrative example of each and a list of the evidence to save for each. To answer your question: the brief doesn't separate these outcomes at the moment. It only says the engine should report the gap rather than invent data.

## Взяли до відома

- «I can prepare two complete input folders and one deliberately incomplete one.»

## Підстави

- «Please give the student an example of each outcome and say what evidence should be saved.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «No invented data to fill gaps when a variable is missing; the engine reports the gap instead»
- «If the existing tolerance already deals with a genuine numerical discrepancy, a pointer to that paragraph will do.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «Reproduction: the reproduced effect size lies within 0.02 of the published value and the test statistic within rounding, or, where it does not, the teacher's independent re-run of the same test on the same file gives the team's number, confirming a real discrepancy.»
- «If the data do not support a claim, I want to be able to give full credit for finding that out.» → `answer`; вже є: `partial`; перевірка: без змін
  - У завданні: «Pass mark: Pass when check 1 holds on at least two of three held-out papers and checks 2 and 3 hold on all three.»

## Попередження

- лист викладачу: 295 слів, межа 250
