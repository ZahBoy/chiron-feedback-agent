# ChironTest4-A07 · Доопрацювати · 2 правки Хірону, 1 відповідь вам

## Можна зробити зараз

Завдання ChironTest4-A07. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Додати до записки практику рядок про випадки, коли порівняння груп надто непевне для висновку.

Що змінити: У Outputs і в описі Practitioner's writer додати третій вердикт для групи: «надто непевно, щоб судити», за правилом непевності, яке студент сам формулює й обґрунтовує в README.

Де: The system.; The agents and prompts.

Вставка англійською:

> Outputs (replace the last clause): ...and a one-page note for a practitioner who administers questionnaires, saying for whom the short form can be used, for whom it cannot, and for which groups the comparison is too uncertain to call under the student's stated uncertainty rule.
> 
> Practitioner's writer: Writes the one-page note for a practitioner, with every number traced to the group loss table and the trade-off stated plainly. For each group with 200 or more validation respondents, the note gives one verdict: usable, not usable, or too uncertain to call. The 'too uncertain' verdict follows an uncertainty rule (for example, based on interval width) that the student states and justifies in the README.

**Правка 2.** Викладач просить: Показувати кількість респондентів валідаційної половини поруч з інтервалами.

Що змінити: Додати до групової таблиці втрат кількість респондентів валідаційної половини для кожної групи поруч з інтервалами; доручити це Group auditor.

Де: The outcome and its test.; The system.; The agents and prompts.

Вставка англійською:

> Outputs (group loss table): the group loss table (per-group validation-half respondent count, per-group correlation with the full score, per-group reliability, d on the full scale and on each short form, per-item differential functioning flags, each with an interval, and the group's count shown next to its intervals)
> 
> Group auditor: Scores each candidate on the validation half overall and per group: validation-half respondent count, correlation with the full score, reliability, d before and after shortening, per-item differential functioning flags, with intervals and the count reported next to them.

**Умови:**

- Поріг 200 респондентів лишається як є; правило непевності стосується лише груп понад цей поріг.
- Студент сам обирає й обґрунтовує, як судити про непевність; викладач не задає числа.
- Викладач не сказав, коли правило має бути зафіксоване; не додавати вимоги про launch commit.
- Чинна перевірка «note states the trade-off honestly» на held-out і захисті тепер охоплює й новий вердикт: читач звіряє його з правилом студента.
- Поріг 200 респондентів лишається як є.

**Зберегти:**

- Pass mark і всі числові пороги (0.02, 0.05, 0.85, половина пунктів).
- Правило 200 респондентів.
- Формулювання pass mark про групи з щонайменше 200 респондентами.
- Решта показників таблиці та інтервали.

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

In your message: “If the data do not support a claim, I want to be able to give full credit for finding that out.”

A07 already gives a pass when a launch prediction fails and the student reports it as failed. Only a prediction rewritten after seeing the data fails. A07 has no worked example of a negative result. Your A07 note asks for different edits, so we have not added one.

In the assignment: “A prediction that failed and is reported as failed passes; a prediction rewritten after seeing the data fails.”

We are asking Chiron to change:

- The practitioner's note will get a third verdict, 'too uncertain to call'. It applies to groups above the 200 cut-off, and students judge it by an uncertainty rule they state and justify themselves.
- The group loss table will show the number of validation-half respondents in each group next to that group's intervals.

## Взяли до відома

- «My colleague took that as a reason to recommend the short form for both.»

## Підстави

- «If the data do not support a claim, I want to be able to give full credit for finding that out.» → `answer`; вже є: `partial`; перевірка: без змін
  - У завданні: «A prediction that failed and is reported as failed passes; a prediction rewritten after seeing the data fails.»
- «Could we ask for a line in the practitioner’s note saying when the comparison is too uncertain to call?» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «and a one-page note for a practitioner who administers questionnaires, saying for whom the short form can and cannot be used.»
- «I’d like the validation counts next to the intervals.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «the group loss table (per-group correlation with the full score, per-group reliability, d on the full scale and on each short form, per-item differential functioning flags, each with an interval)»
