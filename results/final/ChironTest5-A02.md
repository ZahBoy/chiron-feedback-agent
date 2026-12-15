# ChironTest5-A02 · Доопрацювати · 1 правка Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest5-A02. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Обмежити завдання відображеннями відрізка в себе, без прямокутників у R^2.

Що змінити: Прибрати всі згадки про прямокутники (box, R^2) з питання, даних, області застосування, вхідних даних, набору для оцінювання й контрольних відображень.

Де: The question.; DATA; The system.; The eval set.; The held-out check.

Вставка англійською:

> The question: "Students build a certifier: given any self-map of a closed interval in R, written as an elementary expression, the system decides whether the map is a contraction on the interval, ..."
> Scope: "Self-maps of closed intervals in R given by elementary expressions (polynomials, exponentials, trigonometric and rational functions and their compositions); the student may narrow the expression class and must state it in the README."
> Inputs: "A map written as a Python expression or a short function, and a closed interval given by its two endpoints."
> DATA: "... an eval set of at least 8 maps with known behaviour (contractions with known constants on an interval, non-contractions with two fixed points or a divergent orbit, one Newton iteration from the readings), ..."
> The eval set: "five contractions with known constants (from the readings and tutorials), two non-contractions with two fixed points or a divergent orbit, one Newton iteration."
> The held-out check, How many: "8 maps on closed intervals: 5 contractions and 3 non-contractions."

**Умови:**

- Причина правки — прямокутник, а не кількість прикладів: «прикладів можна хоч десять»; кількість не зменшувати.
- Мета — звільнити час, щоб розібрати, чому ітерація збігається.
- Один приклад на відрізку викладач лишає для захисту.

**Зберегти:**

- 8 контрольних відображень (5 стискових, 3 нестискові) і поріг 6 з 8
- чотири перевірки; норма похідної стає |f'|, перевірка на густій сітці працює так само
- рятування студента і жива зміна на захисті (звуження відрізка)
- набір для оцінювання: 5+2+1, з еталонами й джерелами

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

У вашому листі: «Один приклад на інтервалі я собі залишу на захист.»

Це вже передбачено: на захисті ви називаєте одне з восьми контрольних відображень, і після правки всі вони будуть на відрізку. Окремого прикладу поза цими вісьмома текст не передбачає. Якщо потрібен саме такий, напишіть.

У завданні: «the teacher names one held-out map, the student runs the certifier, explains why the constant is valid, and makes one live change (shrinks the set) and reruns»

Просимо Хірона змінити:

- Приберемо прямокутники в площині: в області застосування, вхідних даних, наборі для оцінювання й контрольних відображеннях лишаться тільки відображення відрізка в себе. Кількість прикладів і критерій заліку не зміняться.

## Підстави

- «Давайте цього разу тільки відображення інтервалу в себе.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «Self-maps of closed intervals in R and of closed boxes in R^2 given by elementary expressions (polynomials, exponentials, trigonometric and rational functions and their compositions); the student may narrow the expression class and must state it in the README.»
- «Один приклад на інтервалі я собі залишу на захист.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «the teacher names one held-out map, the student runs the certifier, explains why the constant is valid, and makes one live change (shrinks the set) and reruns»

## Попередження

- пункт 1: числа не з джерел: 1
