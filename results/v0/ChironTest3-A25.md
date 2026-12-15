# ChironTest3-A25 · Доопрацювати · 2 правки Хірону

## Можна зробити зараз

Завдання ChironTest3-A25. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Щоб у підписах під графіком не було мови про вибір: молодші когорти описувати як прогноз, когорти після 40 як фактичні частки.

Що змінити: Додати до промпту writer правило формулювань для підписів: без слів про вибір чи рішення; для когорт до 40 прогнозне формулювання, напрям якого береться з numbers file; для когорт після 40 фактична частка.

Де: The agents and prompts.

Вставка англійською:

> Captions describe outcomes, not motives: never say a cohort 'chooses' or 'decides' not to have children. For cohorts not yet observed to age 40, phrase it as a projection, e.g. (illustrative) 'By the projection, the share of women in this cohort who will have no child by age 40 will be higher than in the previous cohort' — use a comparison only in the direction the numbers file shows. For cohorts already observed at 40, state the observed share.

**Правка 2.** Викладач просить: Щоб і заголовок сторінки для читача не приписував бездітність вибору.

Що змінити: Поширити те саме правило на заголовок і підзаголовки згенерованої сторінки: описувати частку бездітних, а не вибір.

Де: The agents and prompts.

Вставка англійською:

> The page title and section headings must not attribute childlessness to choice; e.g. (illustrative) 'Share of women with no child by age 40, by birth cohort'.

**Умови:**

- Формулювання на кшталт «вища, ніж у попередній» лише тоді, коли прогноз це показує
- Для когорт, яким уже є 40, лише фактичні частки

**Зберегти:**

- Розрахунок і проєкція без змін
- Diff-перевірка, що в тексті лише числа з numbers file
- Критик і його заперечення (postponement versus forgoing тощо)
- Умова eval (4): однокурсник називає прогнозну частку
- Diff-перевірка чисел
- Структура сторінки з Outputs

Нова перевірка: правка 1: без змін; правка 2: без змін

## Спірне

Спірного немає.

## Взяли до відома

- «До самого розрахунку питань немає.»

## Підстави

- «Для молодших когорт я б написала приблизно так: «За прогнозом, частка жінок, які до 40 років не народять жодної дитини, у цій когорті буде вищою, ніж у попередній». Звісно, якщо саме це показує прогноз. Для тих, кому вже є 40, можна просто навести фактичні частки.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «first it turns the numbers into a half page for a general reader using the deinstitutionalization reading for the mechanism, using only numbers from the numbers file, confirmed by a diff check»
- «Гляньте, будь ласка, щоб і в заголовку не було про вибір.» → `change`; вже є: `none`; перевірка: без змін
  - У завданні: «first it turns the numbers into a half page for a general reader using the deinstitutionalization reading for the mechanism, using only numbers from the numbers file, confirmed by a diff check»
