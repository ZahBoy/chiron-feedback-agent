# ChironTest5-A02 · Доопрацювати · 1 правка Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest5-A02. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Залишити в завданні лише відображення замкненого інтервалу в себе, без прямокутників у площині.

Що змінити: Вилучити замкнені прямокутники в R^2 з опису питання, обсягу, входів, набору даних, eval set і відкладеної перевірки; усі приклади мають бути на інтервалах.

Де: The question; DATA; The system; The eval set; The held-out check

Вставка англійською:

> Scope: Self-maps of closed intervals [a, b] in R given by elementary expressions (polynomials, exponentials, trigonometric and rational functions and their compositions); maps on boxes in R^2 are out of scope for this run. Inputs: a map written as a Python expression or a short function, and a closed interval given by its endpoints. Eval set: five contractions on intervals with known constants (from the readings and tutorials), two non-contractions with two fixed points or a divergent orbit, one Newton iteration. Held-out check: 8 maps on closed intervals: 5 contractions and 3 non-contractions.

**Умови:**

- Проблема саме в прямокутнику, а не в кількості прикладів: прикладів може бути й до десяти, тож кількість не зменшувати.
- Викладачка хоче звільнити час на обговорення, чому ітерація збігається.

**Зберегти:**

- 8 відкладених відображень після дедлайну: 5 стисків і 3 нестиски
- Поріг 6 з 8 і чотири перевірки
- Eval set щонайменше з 8 відображень, зокрема ітерація Ньютона
- Захист з однією відкладеною картою та звуженням множини наживо

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Ви писали: «Один приклад на інтервалі я собі залишу на захист.»

Так уже передбачено: на захисті 2026-12-04 ви називаєте одне з відкладених відображень, яких студент не бачив, і він запускає на ньому сертифікатор. Після правки всі відкладені відображення будуть на інтервалах.

У завданні: «the teacher names one held-out map, the student runs the certifier, explains why the constant is valid, and makes one live change (shrinks the set) and reruns»

## Підстави

- «Давайте цього разу тільки відображення інтервалу в себе.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «Self-maps of closed intervals in R and of closed boxes in R^2 given by elementary expressions (polynomials, exponentials, trigonometric and rational functions and their compositions); the student may narrow the expression class and must state it in the README.»
- «Один приклад на інтервалі я собі залишу на захист.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «the teacher names one held-out map, the student runs the certifier, explains why the constant is valid, and makes one live change (shrinks the set) and reruns»
