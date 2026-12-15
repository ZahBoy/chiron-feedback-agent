# ChironTest3-A22 · Доопрацювати · 1 правка Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest3-A22. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Показати на прикладі однієї країни, як працює back-cast.

Що змінити: Після опису перевірки (2) Back-cast додати умовний приклад на вигаданій країні: яку хвилю сховано, що записано до її відкриття, що з чим порівнюється.

Де: The outcome and its test

Вставка англійською:

> Worked example of the back-cast (illustrative: the country and all numbers are invented, not survey values). Take Country X with four waves in the joint file: 1990, 1999, 2008 and 2017. The latest wave, 2017, is hidden: the data reader drops every 2017 row before any computation. Using only 1990, 1999 and 2008, the system projects each measure to 2017 with the same method it uses for 2036 and writes the forecast to the back-cast table, for example attendance at least monthly: central 24%, range 19–29%. Only then does it compute the observed 2017 value from the extracts, say 22%, and print it next to the forecast: covered, error −2 points (observed minus central), range width 10 points. The same is done for believing and belonging.

**Умови:**

- Країна й числа вигадані й позначені як illustrative, щоб не збігатися з жодною контрольною країною чи реальними даними.
- Викладач поки не розсилає завдання групі.

**Зберегти:**

- Три перевірки й поріг заліку без змін.
- Контрольну країну обирає викладач після дедлайну.
- Вимогу не допускати витоку даних останньої хвилі.

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

У вашому листі: «За що конкретно я сьогодні поставлю бал? До 2036-го ми обоє не чекатимемо :)»

Прогноз на 2036 рік серед умов заліку немає. Залік у розділі «The outcome and its test» дають за три речі. Перша: ви самі перераховуєте три числа з файлу опитування. Друга: back-cast, тобто прогноз останньої хвилі, яка вже є в даних, має влучити в діапазон щонайменше для двох показників із трьох. Третя: на країні з однією хвилею система має відмовити.

У завданні: «Pass mark: Pass (at least 10/20) when all three recomputed numbers fall inside the sampling interval the student reports, the back-cast range covers the observed latest-wave value for at least two of the three measures and the range width is printed, and the single-wave country produces a refusal, not a number.»

Просимо Хірона змінити:

- Back-cast зараз описано лише загально, без прикладу на одній країні. Ми додамо умовний покроковий приклад: яку хвилю система ховає, що записує в таблицю back-cast до того, як прочитає цю хвилю, і з чим потім порівнює.

## Взяли до відома

- «Поки що не розсилаю групі.»

## Підстави

- «За що конкретно я сьогодні поставлю бал? До 2036-го ми обоє не чекатимемо :)» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «Pass mark: Pass (at least 10/20) when all three recomputed numbers fall inside the sampling interval the student reports, the back-cast range covers the observed latest-wave value for at least two of the three measures and the range width is printed, and the single-wave country produces a refusal, not a number.»
- «Можете на прикладі однієї країни буквально написати, яку хвилю він ховає, що записує до її відкриття і що потім порівнює? Якщо це вже є, просто покажіть де.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «(2) Back-cast: the system hides the latest wave, forecasts it from earlier waves, and prints the forecast range next to the observed value for each of the three measures.»
