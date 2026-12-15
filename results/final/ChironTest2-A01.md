# ChironTest2-A01 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest2-A01. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Перед запуском AMPL показувати, яку область Держстату до якого вузла прив'язано і що лишилося без пари, і додати це в приклад вхідних даних.

Що змінити: table_builder до запуску planner записує region_mapping.csv: кожен рядок Держстату, вузол із файлу координат, обсяг, спосіб зіставлення; окремий розділ UNMATCHED з рядками й вузлами без пари та їхніми обсягами. Додати умовний приклад цього файлу.

Де: DATA; The system.; The agents and prompts.

Вставка англійською:

> Region mapping. Before the planner is run, table_builder writes `region_mapping.csv` next to the scenario file and prints its UNMATCHED section. It has one row per Derzhstat row: the region name exactly as downloaded, the node id and name from the coordinates file it was joined to, the harvest volume, and the match method (exact, or the manual rule used). Below the line `UNMATCHED` it lists every Derzhstat row with no node and every node with no Derzhstat row, with their volumes. Illustrative example (invented numbers, not real data):
> 
> ```
> derzhstat_name,node_id,node_name,volume_t,match
> Вінницька область,N02,Вінниця,1000000,manual: oblast -> oblast centre
> Волинська область,N03,Луцьк,400000,manual: oblast -> oblast centre
> UNMATCHED
> м. Київ,,,5000,no node in coordinates file
> ,N27,Севастополь,,no Derzhstat row
> ```

**Умови:**

- Причина: назви в Держстаті («Вінницька область») не збігаються з назвами у файлі координат («Вінниця»), тож злиття дає нуль рядків, а пропущену область легко не помітити.
- Файл має з'являтися до запуску AMPL і бути видимим викладачу.

**Зберегти:**

- Запуск однією командою з чистого клону
- Формат сценарного CSV і перевірка опублікованим checker
- Джерело й дата в заголовку кожного файлу
- Три контрольні сценарії та їхній вибір викладачем

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- Додамо до опису вхідних даних файл зіставлення з умовним прикладом. Його створює table_builder ще до запуску AMPL. У файлі буде кожен рядок Держстату, вузол, до якого цей рядок прив'язано, обсяг і спосіб зіставлення. Окремо буде список рядків і вузлів, яким не знайшлося пари, з їхніми обсягами.

## Взяли до відома

- «09:10 — на іграшковій мережі все зійшлося.»

## Підстави

- «Хочу перед запуском AMPL бачити, яку область до якого вузла прив’язали і що залишилось без пари. Можна це додати в приклад вхідних даних?» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «Find the regional harvest table for the chosen commodity and year, download it, convert it to the supply vector with the source row and date recorded in the file header»
