# ChironTest2-A01 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest2-A01. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Показувати до запуску AMPL, яку область Держстату прив'язано до якого вузла і що лишилося без пари.

Що змінити: Додати до вхідних даних і до table_builder таблицю відповідностей «рядок Держстату → вузол» і список рядків та вузлів без пари з обсягами. Таблиця й список мають бути видні до розв'язання моделі. Додати це у приклад вхідних даних.

Де: The system.; The agents and prompts.; DATA

Вставка англійською:

> Region-to-node mapping (illustrative format, not a held-out case). Before the AMPL model is run, table_builder writes mapping.csv with one row per row of the downloaded Derzhstat table: source_row_name (e.g. 'Vinnytska oblast'), node_id (e.g. 'Vinnytsia'), match_method (exact or a stated manual rule), volume_t. Every source row with no node and every node with no source row is listed in unmatched.csv with its volume. Both files are shown in the output before solving, are part of the scenario input, and are reproduced on the clean-clone re-run.

**Умови:**

- Показувати до запуску AMPL
- Має бути видно, чий урожай не потрапив у модель
- Розмістити в прикладі вхідних даних

**Зберегти:**

- Незалежна перевірка сертифіката
- Три приховані сценарії і повторний запуск до шести знаків
- Записана відповідність митних постів
- Шість прикладів у наборі для перевірки

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Взяли до відома

- «09:10 — на іграшковій мережі все зійшлося.»

## Підстави

- «Хочу перед запуском AMPL бачити, яку область до якого вузла прив’язали і що залишилось без пари. Можна це додати в приклад вхідних даних?» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «Find the regional harvest table for the chosen commodity and year, download it, convert it to the supply vector with the source row and date recorded in the file header»
