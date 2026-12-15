# DEMO-A01 · Canteen queue forecaster

Demo course · Introductory Statistics (an invented assignment)

**The question.** When should a student go to the campus canteen to avoid the longest queue, and how far can such advice be trusted?

Each student builds a small forecaster: for a weekday and a time of day it predicts the queue length and says how sure it is. The student chooses what counts as a long queue and which features to use, and defends both choices.

> **DATA**
>
> | Dataset | Where | What the students do |
> |---|---|---|
> | Queue observations | Collected by the group in a shared table | Count people in the queue every ten minutes at lunch and add a row to the shared table |

**Dates.** Launch on Monday of week 3; deadline on Sunday of week 5, 23:59; defence in the practice session of week 6.

**The system.** A repository with one run command. Input: a weekday and a time inside opening hours. Output: the predicted queue length, an interval, and one sentence of advice.

**The eval set.** Five observed days that the student sets aside before building the forecaster and runs on every version.

**The held-out check.** After the deadline the teacher names two days the student has not seen. The student runs the same forecaster on them, and the prediction is compared with the group's counts. The check passes if the mean error is below the target the student stated in week 3.

**The hand-in.** The repository, the exported AI sessions, and one page a week written without AI: what I delegated, what I checked, what I got wrong.

**The rails.** AI may write code and explain errors. Names and photos of people in the queue stay out of the table and out of any AI tool.
