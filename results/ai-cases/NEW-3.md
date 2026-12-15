# NEW-3 · Доопрацювати · 2 правки Хірону

## Можна зробити зараз

Завдання NEW-3. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Залишити лише квадратично сумовний простір і прибрати простір сумовних із набору для перевірки та прихованих прикладів.

Що змінити: Набір для перевірки (8+) і 9 прихованих послідовностей брати лише з квадратично сумовного простору; два приклади «не слабко» обидва з цього простору; у DATA прибрати вимогу охопити обидва простори.

Де: The eval set.; The held-out check.; DATA

Вставка англійською:

> The eval set. At least 8 sequences in the square-summable space that the student writes before building: three strongly convergent with different rates, three weakly but not strongly convergent, two not weakly convergent. Each with verdict, limit and source. The summable space is not in the eval set or the held-out check, but the classifier must still accept it: at the defence you move a sequence there.
> 
> The held-out check. How many: 9 sequences in the square-summable space, 3 per verdict.
> 
> DATA: an eval set of at least 8 sequences in the square-summable space with known verdicts and sources (coordinate vectors, averaged blocks, shifted and scaled tails, examples from Kreyszig and the tutorials), covering all three verdicts.

**Правка 2.** Викладач просить: На захисті кожен переносить свою послідовність у простір сумовних, запускає систему й показує, що слабка й сильна збіжність там збігаються.

Що змінити: У розділі захисту замінити загальне перенесення «в інший простір» на перенесення в простір сумовних, повторний запуск і пояснення збігу на основі властивості Шура.

Де: The check.

Вставка англійською:

> Defence: Ten minutes in the tutorial of 2026-12-18: the teacher names one held-out sequence, the student runs the classifier, explains the dual witness or the epsilon, then moves the sequence to the summable space, reruns, and uses the new verdict and its certificates to show that in the summable space weak and strong convergence coincide (Schur property): the verdict is either strong or not weak, never weak only. If the terms do not lie in the summable space, the classifier must report this from its membership check.

**Умови:**

- Причина: три тижні на два простори забагато.
- Пізніше в листі: на захисті кожен переносить послідовність у простір сумовних і показує збіг слабкої та сильної збіжності, тому система має й далі приймати цей простір.
- Випадок сумовних послідовностей перевіряють лише на захисті.
- Викладач називає це головним моментом завдання.
- Приховані послідовності тепер лише з квадратично сумовного простору, тож перенесення завжди йде в простір сумовних.
- Якщо члени не лежать у просторі сумовних, це має показати перевірка належності в класифікаторі.

**Зберегти:**

- Межі системи разом із простором сумовних і властивість Шура у weak tester
- Частковий випадок простору в шаблоні доведення та чекліст
- Поріг 6 із 9, повторний запуск асистентом із чистого клону
- Десять хвилин, 2026-12-18, послідовність називає викладач
- Пояснення двоїстого свідка або епсилон

Нова перевірка: правка 1: слабша; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- Приберемо простір сумовних послідовностей із набору для перевірки та з прихованих прикладів: усі 9 будуть із квадратично сумовного простору. Проте ви хочете, щоб на захисті послідовність переносили в простір сумовних, тому система мусить і далі з ним працювати. Через це навантаження зменшиться менше, а випадок сумовних послідовностей перевірятимуть лише на захисті, на одній послідовності.
- Уточнимо захист: студент переносить названу послідовність у простір сумовних, запускає класифікатор ще раз і, спираючись на властивість Шура, показує, що там вердикт «лише слабка» неможливий. Якщо члени послідовності не лежать у просторі сумовних, система має сама про це повідомити.

## Взяли до відома

- «Формат захисту мені подобається.»

## Підстави

- «Три тижні на два простори забагато, залиште тільки квадратично сумовні послідовності, а простір сумовних приберіть звідусіль, і з набору для перевірки, і з прихованих прикладів.» → `change`; вже є: `none`; перевірка: слабша
  - У завданні: «How many: 9 sequences, 3 per verdict, across both spaces.»
- «Хочу, щоб на ньому кожен переніс свою послідовність у простір сумовних, запустив систему і показав, що там слабка й сильна збіжність збігаються.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «and makes one live change (moves the sequence to the other space) and reruns»
