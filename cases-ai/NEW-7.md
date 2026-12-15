# Night rebalancing planner for a city bike network

Course: Logistics and Urban Operations

**The question.** Which bike stations should a van visit tonight so that the fewest riders find an empty rack tomorrow morning?

**The system.** Each student builds a planner that takes one night's station file (bikes present, capacity, coordinates) and returns a van route with pickups and drop-offs. The student chooses the demand estimate and the routing method, and explains both choices in the README. Optimisation is done by code. A language model may be used for one thing inside the system: turning the finished route into a half-page note for the van driver.

**Data.** Public trip history of the city bike operator, without rider identifiers. Students download it themselves. At launch everyone receives five practice nights to develop and debug the planner.

**The check.** After the deadline the instructor draws three further nights from a month that the operator publishes only after the deadline. The planner runs from a clean copy. A scoring script compares the number of empty-rack events with a simple rule that refills the emptiest stations first. The run passes if the planner beats this rule on at least two of the three nights and never exceeds van capacity.

**Grading.** 15 points: 8 from the scoring script, 7 given by the instructor for the defence and the work log. The driver's note is not graded.

**Work log.** Raw exports of AI sessions, plus a weekly paragraph written without AI about what was delegated and what was checked.

**Defence.** Ten minutes per student. The instructor closes one station; the student reruns the planner and explains what changed in the route.

**Duration.** Three weeks, individual.
