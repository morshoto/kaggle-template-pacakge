# Notebook topics

From the repository root, run `bash scripts/new-topic.sh 42 experiment baseline`
to create or locate a topic for issue 42. Use Bash, Python 3.10+ with
`fcntl` (Linux or macOS), and Git with worktree support. The script prints
the path and creates a README. Add the runnable notebook and a small results
summary there. Link to the topic from the issue.

| Category | Question |
| --- | --- |
| data | Which rows can we trust? |
| experiment | Does a change improve a fixed baseline? |
| feature | Does a new representation help? |
| model | Which training or inference recipe works? |
| submission | Which exact candidate did we package? |

Numbers advance within each category across linked worktrees. Keep the
generated issue line intact. An issue has one research topic and may have
multiple submission topics with distinct slugs. Separate clones cannot see
each other's allocations. Check for conflicts before merging.

Store large or private outputs in `artifacts/<run-id>/`. Keep reusable code
in `src/`. Record the control, command, input versions, comparison and decision
in the topic README. The starter notebook can stay at its original path.

Run the allocation test with
`uv run --no-project --with pytest python -m pytest tests/experiments/test_notebook_topics.py`.
