# ChironTest1-A01 · Доопрацювати · 1 правка Хірону

## Можна зробити зараз

Завдання ChironTest1-A01. Внесіть лише ці правки, решту не змінюйте.

**Правка 1.** Викладач просить: Викладачка просить описати маленьку стартову конфігурацію для CPU, яка на першій парі дасть один чесний результат для людини, якої модель не бачила.

Що змінити: Додати на початок розділу The build стартову конфігурацію для розминки: що завантажити через MOABB, що вже є в пакетах, що означає «нова людина» (жоден трial цільового суб'єкта не потрапляє в навчання), одна оцінка відносно рівня випадковості з контролем на перемішаних мітках.

Де: The build; The eval set; The held-out check

Вставка англійською:

> Starter configuration (warm-up only; illustrative). The instructor runs it once on free Colab CPU before the first session to confirm it finishes within about 20 minutes, and shrinks it if it does not. Load BNCI2014_001 through MOABB (MOABB downloads the recordings; nothing else needs to be fetched by hand), use two classes (left hand vs right hand) and a classical pipeline (for example CSP + LDA), train on a few subjects and score one target subject the model never saw. 'A new person' means exactly this: no trial of the target subject enters training. Report one chance-referenced score and the shuffled-label control. The starter is not a framing, a protocol or an eval pair: it is not part of the pre-registration, each student replaces or extends it with their own choices in protocol.md, and the starter pair is never drawn as a held-out pair.

**Умови:**

- Проєкт дають за умови, що на першій парі буде хоча б один чесний результат для небаченого суб'єкта
- Стартова конфігурація має вкладатися приблизно в 20 хвилин на CPU; викладачка сама один раз проганяє її перед заняттям і перевіряє час
- Стартова конфігурація не має ставати єдиним варіантом для всіх на захисті
- Під час пробного проходу найбільше часу пішло на те, щоб зрозуміти, що завантажувати, що вже є в пакеті і що означає «нова людина»

**Зберегти:**

- Студент сам формулює протокол, міри, сітку й критерії в protocol.md
- Студент сам обирає eval pairs
- Викладач обирає чотири held-out пари після дедлайну; стартову пару не обирають як held-out
- Відтворення з чистого Colab і hypothesis_judge без змін

Нова перевірка: правка 1: без змін

## Спірне

Спірного немає.

## Взяли до відома

- «Можу сама один раз прогнати її перед заняттям.»

## Підстави

- «Напишіть, будь ласка, з якої маленької конфігурації стартувати на CPU.» → `change`; вже є: `partial`; перевірка: без змін
  - У завданні: «Write protocol.md: the user, what working means, the angle and the measures; choose the eval pairs, load them through MOABB, write the leakage guard and run one measure within subject and across subjects on one dataset with the control; commit the first results JSON.»
