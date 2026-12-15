# Моя розмітка 25 кейсів

Розмітку підготовлено й перевірено за допомогою ШІ. Тут наведено очікувані рішення й пояснення для порівняння з результатами запуску агента.

У рядку **Рішення** напиши одне слово:

- **доопрацювати**: правка слушна, передати Хірону
- **відмовити**: правка забирає навчальну мету, вибір студента або перевірку
- **уточнити**: без відповіді викладача незрозуміло, що робити
- **вже є**: те, що просять, уже написано в завданні
- **погоджено**: викладач бере як є
- **закрито**: викладач сам відмовився від завдання

Якщо в одному відгуку є різні частини, можна написати два слова через «+». Якщо вагаєшся, додай знак питання. **Чому** можна лишати порожнім.

---

## Спільний лист для 3 завдань: ChironTest1-A01, ChironTest1-A02, ChironTest1-A03

```text
Привіт! Пишу одним листом, поки ще пам’ятаю, де саме ми з асистенткою спіткнулися. Вчора ми сіли за звичайний ноутбук і спробували пройти шлях студента. До самої роботи з ЕЕГ дісталися хвилин через сорок: з’ясовували, що качати, що вже є у пакеті і що означає «нова людина». Це трохи змінило мою думку про перші три пропозиції.

A01. Я готова дати цей проєкт, якщо на першій парі ми встигнемо отримати хоча б один чесний результат для людини, якої модель не бачила. Напишіть, будь ласка, з якої маленької конфігурації стартувати на CPU. Можу сама один раз прогнати її перед заняттям. Якщо вкладаємось у 20 хвилин — супер, далі нехай розширюють. Не хотілося б, щоб цю стартову конфігурацію потім видали всім як єдиний варіант для захисту.

A02. Пас цього разу. Якщо коротко — в мене нема людини, яка зможе подивитися на сумнівні компоненти і сказати, чи це справді артефакт. Готовий графік виглядає переконливо навіть тоді, коли зі знятими компонентами щось пішло не так. Переставляти дедлайн чи підбирати нам інший файл сенсу немає.

A03. Тут я сама неправильно прочитала назву й уже встигла сказати групі, що потрібен дешевий шолом :) Бачу тепер, що працюємо із записами. Можна додати на початку одне речення, що купувати прилад не треба і що саме в готовому записі ми змінюємо для порівняння? Решту методики через мій коментар чіпати не варто.

Про два інші напишу в чат, по них колега ще дивиться матеріали.
```

### ChironTest1-A01: Transfer estimator for EEG decoders across people

Питання завдання: How much of a brain decoder's skill is about brains in general and how much about one person, and what would a new user have to do to make one work for them?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest1/A01.md)

**Рішення:** доопрацювати

**Чому:** Додати стартовий запуск на CPU з малим набором готових даних і результатом для однієї людини, чиї записи не потрапили в навчання. Викладачка може заміряти, чи вкладається цей запуск у 20 хвилин. Студенти самі визначають протокол, а викладач обирає нові входи для перевірки вже зафіксованої системи.

### ChironTest1-A02: Brain share auditor for any EEG recording

Питання завдання: When a headband claims to read your focus or your sleep, how much of what it records is brain at all, and does cleaning it change what a machine can say about you?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest1/A02.md)

**Рішення:** закрито

**Чому:** «Пас цього разу» закриває завдання для цієї групи. Викладачка пояснює, що їй бракує фахівця для перевірки сумнівних компонентів.

### ChironTest1-A03: What a cheap cap lets a machine infer

Питання завдання: What could a machine infer about a person from a cheap EEG cap, and under what conditions does that inference stop working?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest1/A03.md)

**Рішення:** доопрацювати

**Чому:** Додати одне речення до вступу: шолом купувати не треба, бо студенти працюють із готовими записами THINGS-EEG2 і можуть, наприклад, порівняти результати для різних наборів електродів.

---

## ChironTest1-A04: Brain versus language model similarity tester

Питання завдання: Do language models and the human brain handle language in similar ways, and what would a fair test of that look like?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest1/A04.md)

```text
[Повідомлення після зустрічі]
Ми поговорили з групою. Я б дала їм одну модель і одну статтю про подібність мовних та мозкових представлень. На парі обговоримо, чи переконує аргумент авторів. Власні запуски я би зняла взагалі, бо на цьому тижні ще інший захист. Можна повернути мені завдання в такій редакції?

[Доповнення за 12 хв]
Щоб не було плутанини: читати код зі статті можна. Здавати свій код або якийсь результат на іншій моделі я не планувала.
```

**Рішення:** відмовити

**Чому:** Якщо прибрати власні запуски, обговорення статті не покаже, чи студент уміє побудувати тест подібності й перевірити його на новій парі «модель — учасник». Статтю можна дати для підготовки й залишити один короткий відтворюваний запуск на новому вході.

---

## ChironTest1-A06: Forecast who can drive an imagined-movement BCI

Питання завдання: Before a person who cannot move spends weeks training a brain-computer interface on imagined movement, can a short, cheap recording tell whether it will work for them, and what should they try first?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest1/A06.md)

```text
A06 — approve. Місце на захисті під цей проєкт залишила.
```

**Рішення:** погоджено

**Чому:** «A06 — approve» підтверджує згоду. Викладачка вже залишила місце на захисті.

---

## ChironTest2-A01: Grain export resilience planner with certified optima

Питання завдання: How resilient is Ukraine's grain export to the loss of any port or border crossing, and what should a farmer or the ministry do differently?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest2/A01.md)

```text
Нотатки з пари, поки не забула

09:10 — на іграшковій мережі все зійшлося.
09:35 — взяли пшеницю за 2021-й. У Держстату рядок «Вінницька область», у нашому файлі з координатами — «Вінниця». Після першого злиття таблиць маємо нуль рядків :)
10:00 — з’єднали вручну. А тепер думаю, що якби в нас загубилась одна область, я б цього на захисті взагалі не помітила. Задачу вони розв’яжуть, сертифікат зійдеться, а куди подівся врожай цілої області?

Повертаю на доопрацювання. Хочу перед запуском AMPL бачити, яку область до якого вузла прив’язали і що залишилось без пари. Можна це додати в приклад вхідних даних?
```

**Рішення:** доопрацювати

**Чому:** У прикладі перед запуском AMPL показати, яку область з’єднали з яким вузлом, які записи лишилися без пари та чи збігається сума врожаю до й після злиття. Сертифікат оптимальності може зійтися навіть тоді, коли з даних зникла ціла область.

---

## ChironTest2-A07: Air quality mapper fitted by own gradient methods

Питання завдання: Where is the air worst for people in a city, and how sure can anyone be about a street with no sensor?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest2/A07.md)

```text
A07 / change. З другим етапом у такому вигляді не встигнемо. Пишу з дороги, детальніше зможу завтра.
```

**Рішення:** уточнити

**Чому:** Що саме потрібно змінити в другому етапі, щоб група встигла його виконати?

---

## ChironTest2-A08: Crop allocation back-caster with KKT certificates

Питання завдання: What will farmers in a region plant next year, and what is a hectare of their land worth to them?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest2/A08.md)

```text
A08 — decline
```

**Рішення:** закрито

**Чому:** «A08 — decline» закриває пропозицію.

---

## ChironTest2-A09: League strength forecaster with binding constraints

Питання завдання: How much of a league table is skill and how much is luck, and how far ahead can next weekend be called?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest2/A09.md)

```text
На полях біля «binding constraints»

А можна мені для пари один приклад з двома табличками прогнозів на той самий тур? Одну як є, другу — якщо трохи послабити активне обмеження. Хочу ткнути в конкретний матч і спитати, чому в них змінилися шанси на перемогу. Бо про множники минулого разу мені всі гарно розказали, а далі тиша.

Лігу для своєї роботи хай вибирають самі, будь ласка.
```

**Рішення:** доопрацювати

**Чому:** Додати приклад із двома таблицями прогнозів на той самий тур. На тих самих даних послабити одне активне обмеження, повторно оцінити модель і пояснити, чому змінилися шанси в одному матчі. Лігу для власної роботи студенти обирають самі.

---

## ChironTest2-A11: Fuel demand estimator certified by KKT conditions

Питання завдання: When petrol or diesel gets dearer, how much less do Ukrainians actually buy, and does the answer hold next month?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest2/A11.md)

```text
Re: прогноз попиту на пальне

> Чи можете дати регіон і місяць для незалежної перевірки?

Місяць підберу. З регіоном зачекайте до завтра, там у мене з квітня до липня дірка в продажах. Ще з’ясовую, що сталося.

Бачу пункт про пропуски. А я у звіті зможу відрізнити, де справді продали нуль, а де за цей місяць нічого не опублікували? Бо якщо мені для цього треба буде лізти в код кожного, то давайте одразу додамо це у звіт.
```

**Рішення:** доопрацювати

**Чому:** Умова вже вимагає позначати пропущені або приховані значення під час підготовки панелі. Додати до звіту статус кожного місяця, щоб відрізнити підтверджений нуль від відсутніх даних. Якщо відомо, що показник не опублікували, вказати це явно. Вибір регіону знадобиться для окремої перевірки.

---

## ChironTest3-A22: Religion in Europe 2036: a country forecaster

Питання завдання: What will religion in Europe look like in 2036: who will believe, belong and practise, and what will that change for how people live together?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest3/A22.md)

```text
Думки після читання, можливо, я пропустила потрібний абзац. Приходить до мене студент з прогнозом на 2036 рік. Він дуже добре розповідає, чому сценарій правдоподібний, і мені особисто близька його інтерпретація. За що конкретно я сьогодні поставлю бал? До 2036-го ми обоє не чекатимемо :)

У тексті далі бачила слово back-cast. Можете на прикладі однієї країни буквально написати, яку хвилю він ховає, що записує до її відкриття і що потім порівнює? Якщо це вже є, просто покажіть де. Поки що не розсилаю групі.
```

**Рішення:** вже є

**Чому:** Дати викладачці посилання на пункт (2) «Back-cast» у розділі «The outcome and its test». Якщо в умовної країни є хвилі 2008, 2017 і 2022 років, система спочатку ховає дані за 2022 рік, а за двома попередніми хвилями записує прогнозні діапазони для віри, релігійної належності й практики. Потім зіставляє їх із фактичними значеннями 2022 року. Для проходження цієї частини перевірки діапазони мають охопити щонайменше два з трьох значень, а їхню ширину треба вказати.

---

## ChironTest3-A23: Social mobility by cohort: an estimator and calculator

Питання завдання: Does where your parents started still decide where you end up in life, and is that grip loosening or tightening in your country?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest3/A23.md)

```text
Не беремо. До теми мобільності повернуся з іншим набором студентів.
```

**Рішення:** закрито

**Чому:** «Не беремо» стосується поточної групи. З іншим набором студентів до теми ще можуть повернутися.

---

## ChironTest3-A24: Who helps whom: a social capital mapper

Питання завдання: When people in your country need a job, money or care, who do they turn to, and does knowing many different kinds of people really pay off?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest3/A24.md)

```text
Маю зустрічну пропозицію для семінару. Нехай кожен принесе коротку історію про допомогу, яку отримав або надав, а ми разом побудуємо на дошці карту зв’язків. Без завантаження опитування і без окремого інструмента: за підсумками розмови кожен здасть пів сторінки рефлексії. Для мого семінару це була б хороша робота. Можемо записати її як виконаний проєкт Хірона?
```

**Рішення:** відмовити

**Чому:** Історіями й картою на дошці можна почати семінар. Сама рефлексія не покаже, чи вміє студент перевірити своє припущення на даних опитування. Для проєкту залишити невеликий інструмент, що дає змогу повторити аналіз для іншої країни.

---

## ChironTest3-A25: Childless by forty: a cohort projector

Питання завдання: Will the people now in their twenties in your country have children by forty, and how sure can anyone be?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest3/A25.md)

```text
Правка до підпису під графіком. У пробній версії група написала «ця когорта частіше обирає не мати дітей». Я б за таке на семінарі зняла бал. Звідки ми знаємо, хто що обирав?

Для молодших когорт я б написала приблизно так: «За прогнозом, частка жінок, які до 40 років не народять жодної дитини, у цій когорті буде вищою, ніж у попередній». Звісно, якщо саме це показує прогноз. Для тих, кому вже є 40, можна просто навести фактичні частки.

Гляньте, будь ласка, щоб і в заголовку не було про вибір. До самого розрахунку питань немає.
```

**Рішення:** доопрацювати

**Чому:** У заголовку й підписі вказати частку жінок, які до 40 років не народили жодної дитини. Для молодших когорт це прогноз із невизначеністю, для когорт, що вже досягли 40 років, — спостережена частка. Дані про народження не дають підстав говорити про мотиви.

---

## ChironTest3-A26: Has the gender revolution stalled? A stall tester

Питання завдання: Is the march towards equality between women and men in your country still moving, slowing or going backwards, and on which front?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest3/A26.md)

```text
Беру A26 як є. Це той приклад, на якому хочу показати групі, що дві часові ділянки одного ряду можуть розповідати різні історії.
```

**Рішення:** погоджено

**Чому:** «Беру A26 як є» закриває питання. На цьому прикладі викладачка покаже, як різні відтинки одного ряду можуть давати різні висновки.

---

## Спільний лист для 5 завдань: ChironTest4-A02, ChironTest4-A03, ChironTest4-A04, ChironTest4-A06, ChironTest4-A07

```text
Review note for the teaching meeting

I tried reading these five briefs as the person who will have to mark the work. What I am missing in several places is an example of a perfectly respectable negative result. The students in this group are quite good at making output look convincing. If the data do not support a claim, I want to be able to give full credit for finding that out. Below are my notes by proposal. The requests are different even where the marking concern is the same.

A02 / Reproducing a published finding — return for editing

I tested the input instructions with a colleague. We picked an open paper, found a CSV, and only then realised that the response categories were described in a supplement we could not download. Is that a failed reproduction? As an assessor I would record “insufficient documentation”. That is different from “the numbers disagree”. Please give the student an example of each outcome and say what evidence should be saved. If the existing tolerance already deals with a genuine numerical discrepancy, a pointer to that paragraph will do. I do not need a new threshold. I can prepare two complete input folders and one deliberately incomplete one.

A03 / Wellbeing forecast — decline for the current group

The lab where I could have introduced the survey weights has been reassigned. This is a timetabling decision and the other project has already been announced. Please close this one for this run. I would like to keep the brief on file for next year, but there is no revision to commission today.

A04 / Empirical types — question in the margin

I got stuck on “matches solutions”. Suppose I split ten respondents into two sets of five and cluster each set separately. I now have two lists of labels for entirely different people. Whose labels am I comparing when I calculate the adjusted Rand index? Could you walk me through one toy example, right down to the two columns I would put into the calculation? I’d also like to see what a score just below the student’s chosen threshold would mean for the verdict. I’m happy to leave the choice of algorithm to them.

A06 / Replication forecast — suggested shortcut from our meeting

Preparing a genuinely new paper for every demonstration will be difficult. Could I publish the entire bank with the replication outcomes on Monday, let teams develop against it, and ask them to report their best score on that same bank on Friday? That would fit our timetable. I realise that the score would mean something different. I would appreciate a concrete account of what I could still claim about a team that scores well, or a different arrangement using the same small bank.

A07 / Short form of a scale — provisional request

One of the groups in my trial run had 215 respondents in the validation half, so it cleared the 200 cut-off. The two groups had almost identical correlations with the full scale. My colleague took that as a reason to recommend the short form for both. I’m less sure. The interval for the smaller group was wide enough that I’d hesitate to recommend it to anyone on that evidence. Could we ask for a line in the practitioner’s note saying when the comparison is too uncertain to call? I’d like the validation counts next to the intervals. Keep the 200 rule as it stands and let the students justify how they judge uncertainty above that cut-off.

For the minutes: only the second item is closed for this cohort. The others above are questions or edits, not permission to distribute the current briefs.
```

### ChironTest4-A02: Reproduction engine for published psychology findings

Питання завдання: How much of published psychology holds up when someone else redoes the numbers from the authors' own data?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest4/A02.md)

**Рішення:** доопрацювати + вже є

**Чому:** Додати два приклади. Якщо додаток з описом категорій недоступний, зберегти посилання й зафіксувати, яких відомостей бракує. Для підтвердженої числової розбіжності зберегти файл даних, відповідність змінних, опубліковані й отримані числа та результат незалежного перезапуску. Чинний допуск і спосіб підтвердження вже є в пункті (1) розділу «The outcome and its test».

### ChironTest4-A03: Wellbeing forecaster for any European Social Survey country

Питання завдання: Are Europeans getting happier or unhappier, and who will be worst off in 2030?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest4/A03.md)

**Рішення:** закрито

**Чому:** Заняття, на якому мали пояснити ваги опитування, віддали під інше, а групі вже оголосили інший проєкт. Викладачка просить закрити цей запуск і зберегти завдання на наступний рік.

### ChironTest4-A04: Type finder that tests whether people come in types

Питання завдання: Do people really come in types, like introverts and extraverts, or is everyone on a sliding scale?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest4/A04.md)

**Рішення:** доопрацювати

**Чому:** Пояснити, як отримати дві мітки для кожної людини. Наприклад, навчити дві моделі на різних половинах даних і застосувати обидві до спільної контрольної п’ятірки в тому самому порядку. Для колонок (1, 1, 2, 2, 2) і (1, 1, 1, 2, 2) індекс ARI ≈ 0,167. Якщо студент обрав поріг 0,17, стабільність за цим критерієм не підтверджено. Алгоритм і поріг обирає студент.

### ChironTest4-A06: Replication forecaster for published psychology findings

Питання завдання: Which psychology findings would hold up if someone ran the study again, and can you tell from the published paper alone?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest4/A06.md)

**Рішення:** відмовити

**Чому:** Високий бал на банку з відомими відповідями показує, наскільки добре модель працює на прикладах, до яких її вже могли підлаштувати. З того самого банку можна відкласти частину прикладів, зафіксувати модель перед оцінюванням і на відкладених прикладах порахувати оцінку Браєра для моделі й для прогнозу за часткою успішних реплікацій у навчальних даних.

### ChironTest4-A07: Short-form builder with a group fairness audit

Питання завдання: When a questionnaire is cut short to save time, who does it stop measuring well, and can a shorter version be built that treats every group fairly?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest4/A07.md)

**Рішення:** доопрацювати

**Чому:** Поруч з інтервалом показувати кількість учасників кожної групи у валідаційній вибірці. Поріг у 200 осіб лишається. Навіть вище порога інтервал може бути надто широким для рекомендації, і в записці для практика це слід пояснити за критерієм, який обґрунтують студенти.

---

## ChironTest5-A02: Certifier for iterative solvers and fixed points

Питання завдання: How can we know that repeating a simple rule will settle on one answer, how fast it gets there, and when it will not?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest5/A02.md)

```text
Ні, я, мабуть, невдало пояснила на зустрічі. Прикладів можна хоч десять, я про прямокутник :)

Давайте цього разу тільки відображення інтервалу в себе. Поки ми з ними випишемо все для двох координат, на запитання «а чому воно взагалі збігається?» знову залишиться хвилина в кінці пари. Один приклад на інтервалі я собі залишу на захист.
```

**Рішення:** доопрацювати

**Чому:** Лишити тільки відображення замкнених інтервалів у себе. Приклади на прямокутниках замінити в навчальному й прихованому наборах, зберігши перевірку стиску та межі похибки. Один новий інтервальний приклад лишити для захисту.

---

## ChironTest5-A03: Norm-comparison engine for finite and infinite dimension

Питання завдання: Does it matter which way you measure the distance between two objects, and when does the choice start to matter?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest5/A03.md)

```text
A03 | рішення: повернути | причина: не збігається з тим, що я хотіла перевіряти в цій темі. Потрібно ще обговорити на кафедрі.
```

**Рішення:** уточнити

**Чому:** Яке саме вміння має перевіряти завдання з цієї теми? Від цього залежить, що запропонувати після обговорення на кафедрі.

---

## ChironTest5-A04: Classifier for strong and weak convergence

Питання завдання: Can something come closer and closer to a target in every measurement you make, and still never arrive?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest5/A04.md)

```text
А можна на захисті відповідати письмово? Нову послідовність даю на місці, студент при мені запускає класифікатор і тут же на аркуші пояснює, звідки взявся такий висновок.

Маю конкретну людину на увазі, але я б одразу вписала цю опцію для всіх, щоб не довелося окремо просити при всій групі.
```

**Рішення:** доопрацювати

**Чому:** Дозволити всім письмово пояснити висновок під час захисту за тими самими критеріями. Як і передбачено умовою, студент запускає класифікатор на новій послідовності, отриманій на місці, і повторює запуск після зміни простору.

---

## ChironTest5-A05: Orthogonal approximator with completeness probe

Питання завдання: Can every sound, shape or yearly rhythm be rebuilt from finitely many simple waves, and how much is lost when we stop?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest5/A05.md)

```text
Мій коментар до пункту про здачу: мені для лекції насправді потрібна одна якісна ілюстрація наближення функції. Я надішлю свою функцію всім. Давайте залишимо у здачі тільки графік для неї у векторному форматі. Репозиторії відкривати й змінювати вхід при оцінюванні не буду. Можна так спростити?
```

**Рішення:** відмовити

**Чому:** Один графік для відомої функції не дасть перевірити роботу програми на новому вході, похибку наближення й висновок про повноту. Векторний графік можна додати як ілюстрацію для лекції, а для оцінювання зберегти код і перевірку на нових входах.

---

## ChironTest5-A06: Mapping where automated inverse certificates break

Питання завдання: When a computer inverts a rule near a known answer, how far around that answer is the recovered input the only one, and which rules make that guarantee nearly useless?

[Повне завдання](../chiron-feedback-challenge/cases/ChironTest5/A06.md)

```text
Витяг з обговорення з асистентом

1. Нам обом бракує прикладу, як має виглядати перший рядок сертифіката. От я відкриваю студентську роботу і хочу одразу бачити, навколо якої точки, в якому радіусі і за яких умов студент гарантує однозначність. Можете показати це на одній простій функції на початку умови?

2. Із захистом поки не домовились. Маю одну пару на всіх. Я за те, щоб кожен на місці витягнув функцію з точкою і при мені отримав сертифікат. Асистент каже, що до останніх трьох ми так і не дійдемо. Пропонує розіслати ті ж приклади наперед і на парі тільки пройтися по готових сертифікатах.

Його аргумент — до того часу він уже прожене код на шести нових прикладах. З кодом згодна. Але в мене минулого року студент дуже добре пояснив готовий розв’язок, а коли я посунула точку на одиницю, навіть не знав, з чого почати.

Що з цього можна встигнути за пару? Прошу окремо відповісти на другий пункт, бо з першим ми й самі якось дамо раду.
```

**Рішення:** доопрацювати + відмовити

**Чому:** 1. Додати зразок першого рядка: для F(x₁, x₂) = (x₁ + x₁²/4, x₂) з центром (0, 0) кожне y з ‖y‖∞ ≤ 3/4 має рівно один прообраз у кулі ‖x‖∞ ≤ 1. Відображення x ↦ y − (x₁²/4, 0) переводить цю кулю в себе й стискає відстані щонайменше вдвічі. 2. Наперед роздати тільки тренувальні приклади. Шість прихованих запусків асистента перевіряють код. Для короткого захисту кожен на місці отримує нову пару «функція — точка», запускає систему без ШІ та пояснює одну константу. Чи вистачить пари на короткі індивідуальні перевірки, залежить від розміру групи й тривалості заняття.
