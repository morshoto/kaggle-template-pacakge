# Learn from previous solutions

Start with a failure in the current baseline. Search for competitions with
similar prediction units, metrics or deployment constraints. Follow indexes
and summaries back to the original write-up, notebook or paper. If access is
limited, mark what you could verify and leave missing details unknown.

Copy [the reference card](template.md) to `<competition>-<method>.md`.
Add a row below. Check rules and licenses before importing data, weights
or code. A citation alone does not establish permission.

| Source | Transfer hypothesis | Trial | Decision |
| --- | --- | --- | --- |
| Link to card | One change and why it might help | Issue or finding | Pending |

## Worked example

Suppose a winning solution encoded historical sales by store. Its authors
validated on future purchases at known stores. Our evaluation holds out
entire stores. The published gain cannot tell us how well that feature works
for a new store. Test a region-level aggregate on the same held-out stores
as the baseline, fitting the aggregate on training rows only. Record cold-start
coverage and the paired score change. Link negative results here too.
