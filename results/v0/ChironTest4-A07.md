# ChironTest4-A07 · Доопрацювати · 2 правки Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest4-A07. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Додати до записки практику рядок про те, коли порівняння груп надто непевне для висновку.

Що змінити: У записці практику для кожного порівняння груп указати, чи можна зробити висновок, чи доказів замало. Студент сам формулює й обґрунтовує свій критерій непевності.

Де: The system.; The agents and prompts.; The held-out check.

Вставка англійською:

> The practitioner's note includes, for each group comparison, a line saying whether the evidence is strong enough to call or too uncertain to call. The student states and justifies their own uncertainty criterion (illustrative: interval width compared with the observed between-group difference). The 200-respondent minimum is unchanged; the criterion applies to groups above it.

**Правка 2.** Викладач просить: Показувати кількість респондентів валідаційної половини поруч з інтервалами.

Що змінити: У таблиці втрат за групами для кожної групи вказати кількість респондентів у валідаційній половині поруч з інтервалами.

Де: The outcome and its test.; The system.; The agents and prompts.

Вставка англійською:

> Each group row in the group loss table reports the number of validation-half respondents next to its intervals.

**Умови:**

- Поріг у 200 респондентів лишається без змін.
- Критерій непевності вище цього порогу обирає й обґрунтовує студент.

**Зберегти:**

- Поріг у 200 респондентів у валідаційній половині
- Інтервали в таблиці втрат за групами
- Перевірка на відкладених парах і повторний запуск з новим seed
- Поріг у 200 респондентів
- Допуски 0.02 і 0.05 під час повторного запуску
- Відбір лише на навчальній половині

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

You wrote: “If the data do not support a claim, I want to be able to give full credit for finding that out.”

A07 already gives full credit for a negative result. The pass mark says a launch prediction that failed and is reported as failed passes. Only a prediction rewritten after seeing the data fails. The outputs must also state the result whether or not the prediction held.

In the assignment: “A prediction that failed and is reported as failed passes; a prediction rewritten after seeing the data fails.”

## Взяли до відома

- «The others above are questions or edits, not permission to distribute the current briefs.»

## Підстави

- «If the data do not support a claim, I want to be able to give full credit for finding that out.» → `answer`; вже є: `full`; перевірка: без змін
  - У завданні: «A prediction that failed and is reported as failed passes; a prediction rewritten after seeing the data fails.»
- «Could we ask for a line in the practitioner’s note saying when the comparison is too uncertain to call?» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «and a one-page note for a practitioner who administers questionnaires, saying for whom the short form can and cannot be used.»
- «I’d like the validation counts next to the intervals.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «the group loss table reports every group with at least 200 validation respondents, with an interval»
