# ChironTest5-A06 · Доопрацювати · 1 правка Хірону, 1 спірне вам

## Можна зробити зараз

Завдання ChironTest5-A06. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Показати на одній простій функції на початку умови, як має виглядати перший рядок сертифіката.

Що змінити: Додати на початку умови один умовний зразок першого рядка сертифіката (точка, норма, радіус, умова однозначності) і вимогу, щоб кожен сертифікат починався з такого рядка.

Де: The question.; The system.

Вставка англійською:

> Illustrative certificate headline (not one of the held-out maps and not the reserved worked example): 'F(x, y) = (x + 0.5*y**2, y - 0.5*x**2) is locally invertible and injective on the closed max-norm ball of radius r = 0.5 around a = (0, 0), because on that ball ||DF(x, y) - I||_inf = max(|x|, |y|) <= 0.5 < 1 (contraction constant q = 0.5; contraction mapping principle, Lecture 10, applied to local inversion as in Lecture 16).' Every certificate opens with one such line: the base point, the norm, the certified radius, and the condition that guarantees the recovered input is the only one.

**Умови:**

- Приклад має бути простим і стояти на початку умови
- Викладач і асистент кажуть, що з цим пунктом впораються й самі; правка невелика

**Зберегти:**

- Решта формату сертифіката й JSON-запису
- Приклад не має збігатися з зарезервованим розібраним прикладом, його масштабованими чи поверненими версіями і з жодною прихованою функцією
- Спосіб перевірки незалежним скриптом

**Ще не вирішено, не змінювати:**

- «Пропонує розіслати ті ж приклади наперед і на парі тільки пройтися по готових сертифікатах.»

Нова перевірка: правка 1: без змін

## Спірне

Ви писали: «Пропонує розіслати ті ж приклади наперед і на парі тільки пройтися по готових сертифікатах.»

Якщо приклади відомі наперед, захист перевіряє підготовлене пояснення, а не вміння самому без ШІ сертифікувати нову функцію. Саме це підвело вашого торішнього студента. Перевірка коду на шести прихованих прикладах лишається, але окремої перевірки кожного студента на новому прикладі вже не буде.

У завданні: «Defence: The teacher hands the student a new map and base point in the room, inside the scope and not among the held-out six; the student, with their own repository and no AI, runs the system on it, explains one constant in the resulting certificate by hand, changes the bounding strategy or the norm live, and says whether the result supports or weakens their thesis.»

Можна так: Щоб усе вмістилося в одну пару: на початку роздайте всім нові функції з точками, і всі запускають свої системи одночасно. З кожним особисто: пояснити одну константу вручну і сказати, чи результат підтримує тезу. Живу зміну норми чи стратегії оцінки робіть, якщо лишиться час. Приклади можна розіслати наперед для тренування, але на парі зсуньте точку чи змініть коефіцієнт. Скільки часу на кожного студента, вирішуєте ви.

## Підстави

- «Нам обом бракує прикладу, як має виглядати перший рядок сертифіката. От я відкриваю студентську роботу і хочу одразу бачити, навколо якої точки, в якому радіусі і за яких умов студент гарантує однозначність. Можете показати це на одній простій функції на початку умови?» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «One run produces a JSON record and a one-page certificate: the verdict, the certified radius, the chain of inequalities with every constant, the numerical inverse's error on the ball, the smallest colliding radius the breaker found (or 'none found up to R'), and the ratio of certified to observed radius.»
- «Пропонує розіслати ті ж приклади наперед і на парі тільки пройтися по готових сертифікатах.» → `refuse`; вже є: `none`; перевірка: зникає
  - У завданні: «Defence: The teacher hands the student a new map and base point in the room, inside the scope and not among the held-out six; the student, with their own repository and no AI, runs the system on it, explains one constant in the resulting certificate by hand, changes the bounding strategy or the norm live, and says whether the result supports or weakens their thesis.»

## Попередження

- лист викладачу: 190 слів, межа 180
