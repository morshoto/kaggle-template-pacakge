# Competition strategy

Fill this in before allocating the first expensive run. Update it when a
decision changes. Keep dated observations in [the log](Log.md).

| Decision | Record |
| --- | --- |
| Objective | Target, prediction time, unit, metric, direction and tie handling |
| Constraints | Rules link and date checked, allowed assets, runtime, submission budget |
| Baseline | Smallest reproducible command, input version and expected output |
| Validation | [Split design](CV.md), known mismatch and reserved evaluation |
| Main failure | A measured slice, support and cost of errors |
| Next bet | One change, reason, owner, budget and stopping rule |

## From evidence to a decision

1. Pick an observed failure. Consult [previous solutions](references/README.md)
   and record why a method might transfer.
2. Write down the minimum useful gain and acceptable resource cost. Compare
   with a pinned control. Keep exploratory results separate from confirmation.
3. Record the decision in a [finding](findings/findings_template.md).
   Link any submitted version to [the score table](Score.md).
4. At the end of a campaign, complete [the retrospective](Retrospective.md).
