# ChironTest1-A01 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest1-A01. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Дати маленьку стартову конфігурацію для CPU, щоб на першій парі отримати чесний результат для небаченої людини.

Що змінити: Додати в The build стартову конфігурацію: що встановити, датасет, суб'єкти для навчання, цільовий суб'єкт, простий конвеєр, сід, контроль. Позначити її як reserved worked example і виключити з контрольних пар.

Де: The build; The eval set; The held-out check

Вставка англійською:

> Starter configuration (illustrative warm-up, not a template for your protocol). Goal for the first session: one honest score for a person the model never saw. A 'new person' is the target subject: none of their trials enters training. Install: pip install moabb (this also installs MNE and scikit-learn); MOABB downloads the recordings the first time you use them, and nothing else needs to be downloaded by hand. Dataset: BNCI2014_001, paradigm LeftRightImagery (two classes), first session only. Training subjects: 1-4. Target subject: 5. Pipeline: CSP (4 components) + LDA, seed 42. Output: the chance-referenced score on subject 5 plus the shuffled-label control. This pair is the reserved worked example: it is excluded from your eval set and is never used as a held-out pair. Once it runs, widen it under your own framing, measures and grid in protocol.md.

**Умови:**

- Проєкт дають за умови, що на першій парі буде хоча б один чесний результат для небаченої людини.
- Мета до 20 хв, але час ніхто не вимірював: викладачка перевірить сама одним прогоном перед заняттям; якщо довше, зменшити кількість суб'єктів для навчання.
- На пробі багато часу пішло на те, що качати, що вже є в пакеті і що таке «нова людина»: це треба пояснити.
- Стартова конфігурація не може бути єдиним варіантом для захисту.

**Зберегти:**

- Формулювання, метрики, сітку та критерії студент обирає сам і фіксує заздалегідь у protocol.md
- Контрольні пари обирає викладач, повторний запуск і поріг заліку не змінюються
- Захист на контрольній парі, яку називає викладач

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Відповідь викладачу

Просимо Хірона змінити:

- У розділ The build додамо невелику стартову конфігурацію для CPU. Вона пояснить, що треба встановити, і дасть результат для людини, якої модель не бачила, разом із контролем. Її позначимо як розминку. Ця пара не потрапить ні в набір для тренування, ні в контрольні пари. На захисті студент усе одно запускає пару, яку називаєте ви. Чи вкладається вона у 20 хвилин, покаже ваш пробний прогін.

## Взяли до відома

- «Можу сама один раз прогнати її перед заняттям.»

## Підстави

- «Напишіть, будь ласка, з якої маленької конфігурації стартувати на CPU.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «choose the eval pairs, load them through MOABB, write the leakage guard and run one measure within subject and across subjects on one dataset with the control»
