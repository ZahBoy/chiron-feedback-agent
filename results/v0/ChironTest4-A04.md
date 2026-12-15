# ChironTest4-A04 · Доопрацювати · 2 правки Хірону

## Можна зробити зараз

Завдання ChironTest4-A04. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Викладач просить покроковий іграшковий приклад: чиї мітки порівнюються в ARI і які саме дві колонки йдуть у розрахунок.

Що змінити: Пояснити «matches solutions» умовним прикладом: обидві колонки описують тих самих людей із половини B. Перша колонка: власні мітки B, друга: мітки, перенесені з моделі половини A.

Де: The agents and prompts.

Вставка англійською:

> Worked toy example (illustrative only; not a held-out case). Ten respondents, R1–R10, are split at random into half A (R1–R5) and half B (R6–R10). Cluster half A with the chosen algorithm at k = 2 and keep the fitted model. Cluster half B on its own at k = 2. Then assign each half-B respondent to a half-A cluster using the half-A model (for k-means, the nearest centroid; for another algorithm, the student states how new cases are assigned). The adjusted Rand index is computed on two columns for the same five people, R6–R10: column 1 = labels from clustering B on its own (1, 1, 2, 2, 2); column 2 = labels transferred from A's model (2, 2, 1, 1, 1). Here ARI = 1.00: the cluster numbers are swapped, but ARI ignores label names, so no relabelling is needed. Respondents from half A never appear in these two columns.

**Правка 2.** Викладач просить: Викладач хоче бачити, що означає для вердикту оцінка трохи нижча за поріг студента.

Що змінити: Додати умовний приклад межової оцінки: ARI трохи нижче порогу дає вердикт «no stable types» разом з оцінкою. Пояснити, що такий негативний результат повноцінний і може отримати повний бал.

Де: The outcome and its test.

Вставка англійською:

> Reading a borderline score (illustrative numbers only; the student's own threshold applies). Suppose the student's stability threshold is 0.60 and the split-half adjusted Rand index at the chosen k is 0.58. The verdict is 'no stable types', reported together with the score, the threshold and the k it was computed at. This is a legitimate negative result: on a real file it earns full credit when the numbers reproduce from a clean clone and the plain-language page states plainly that the data do not support types. At the defence the student explains how close the score was to the threshold and whether a second seed moves it across.

**Умови:**

- Приклад викладача: десять респондентів, дві групи по п'ять
- Вибір алгоритму лишається за студентом, тому правило перенесення міток не прив'язувати лише до k-means
- У загальній частині листа викладач просить приклад цілком гідного негативного результату, за який можна дати повний бал, бо студенти вміють робити результат переконливим на вигляд

**Зберегти:**

- Студентські алгоритм, правило зупинки й поріг стабільності
- Перевірка на відкладених файлах 2026-12-08 і критерій заліку
- Захист 2026-12-10
- Поріг стабільності обирає й захищає студент
- Три перевірки відкладеного набору і критерій заліку
- Перевірка вердикту на другому seed

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Взяли до відома

- «I’m happy to leave the choice of algorithm to them.»

## Підстави

- «Could you walk me through one toy example, right down to the two columns I would put into the calculation?» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «Runs the student's one chosen algorithm over a range of k, applies the stopping rule in the config, splits the data at random, re-clusters each half, matches solutions, computes the adjusted Rand index and applies the student's threshold to return the verdict.»
- «I’d also like to see what a score just below the student’s chosen threshold would mean for the verdict.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «the split-half adjusted Rand index at that number, and a verdict: k stable types, or no stable types.»
