# ChironTest3-A25 · Доопрацювати · 2 правки Хірону

## Можна зробити зараз

Завдання ChironTest3-A25. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Підписи під графіками мають описувати результат, а не вибір жінок, за запропонованим зразком.

Що змінити: Додати правило формулювання підписів на сторінці для читача: для молодших когорт — прогнозована частка без дитини до 40 із напрямом за прогнозом, для когорт після 40 — фактичні частки; заборонити слова про вибір.

Де: The system.; The agents and prompts.

Вставка англійською:

> Caption rule for the reader page: captions under the charts describe outcomes, not choices — the HFD tables show whether women had a child, not why. For cohorts not yet forty, write along these lines: "By the projection, the share of women in this cohort who will have no child by age 40 will be higher than in the previous cohort", using higher, lower or about the same according to what the projection actually shows. For cohorts already past forty, you may simply state the observed shares. No caption says that a cohort or women "choose" or "decide" not to have children.

**Правка 2.** Викладач просить: У заголовках сторінки для читача теж не має бути слів про вибір.

Що змінити: Поширити правило без формулювань про вибір на заголовки сторінки для читача й половини сторінки від writer.

Де: The agents and prompts.

Вставка англійською:

> Headings on the reader page follow the same rule: no heading says or implies that women or a cohort chose not to have children (illustrative: "Share of women with no child by age 40, by birth cohort").

**Умови:**

- Напрям («вищою» тощо) писати лише тоді, коли саме це показує прогноз
- Для когорт, яким уже 40, можна просто навести фактичні частки
- Підстава: дані не показують, хто що обирав

**Зберегти:**

- Проєкція з діапазоном для неповних когорт
- Пояснення механізму через деінституціоналізацію в тексті
- Лише числа з numbers file і diff-перевірка
- Back-cast, eval set, held-out перевірка і критерій заліку
- Пояснення механізму через деінституціоналізацію
- Решта виходів, перевірок і критерію заліку

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- Додамо правило для підписів під графіками. Для когорт, молодших за 40, підпис називає прогнозовану частку жінок без дітей до 40 років. Напрям («вища», «нижча», «приблизно така сама») береться з того, що справді показує прогноз. Для старших когорт можна навести фактичні частки. Слів про вибір у підписах не буде.
- Те саме правило діятиме й для заголовків на сторінці для читача: жоден заголовок не казатиме і не натякатиме, що жінки чи когорта обрали не мати дітей.

## Взяли до відома

- «До самого розрахунку питань немає.»

## Підстави

- «Для молодших когорт я б написала приблизно так: «За прогнозом, частка жінок, які до 40 років не народять жодної дитини, у цій когорті буде вищою, ніж у попередній». Звісно, якщо саме це показує прогноз. Для тих, кому вже є 40, можна просто навести фактичні частки.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «A one-page result for a general reader: the observed childlessness curves by cohort, the projection with a range for the incomplete cohorts, the back-cast table with the error, a limitations paragraph; plus a machine-readable numbers file with a source row per value.»
- «Гляньте, будь ласка, щоб і в заголовку не було про вибір.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «generates the reader page from the numbers file»
