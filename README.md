# Asqueel notebooks

Executable companions to the first ten video lessons at https://asqueel.org/learn/.
Each lesson starts with fictional data and installs the course environment
(`asqueel==0.12.1` and `asqueel-migration==0.7.3`).
Run all cells in order in a fresh kernel. Restarting the kernel discards the in-memory SQLite data.

Lesson 6 covers GROUP BY and HAVING; lesson 7 focuses on fetch formats and CSV/JSON export.
Lesson 8 (best buyer) is optional. After lesson 7 you can go directly to lesson 9.
Lesson 9 teaches writes and transactions; lesson 10 adds Python triggers.
Neither notebook requires the optional exercise.

| Lesson | Run online | Website |
| --- | --- | --- |
| 1. Welcome: your first table | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-01.ipynb) | [Lesson](https://asqueel.org/learn/01-what-is-asqueel/) |
| 2. Customers, invoices and relationship paths | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-02.ipynb) | [Lesson](https://asqueel.org/learn/02-installation-first-db/) |
| 3. Filter and sort through relationships | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-03.ipynb) | [Lesson](https://asqueel.org/learn/03-the-recipe/) |
| 4. Aliases and formula columns | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-04.ipynb) | [Lesson](https://asqueel.org/learn/04-keys-and-constraints/) |
| 5. Aggregate related records | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-05.ipynb) | [Lesson](https://asqueel.org/learn/05-related-aggregates/) |
| 6. Group by and HAVING | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-06.ipynb) | [Lesson](https://asqueel.org/learn/05-relations/) |
| 7. Fetch and export | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-07.ipynb) | [Lesson](https://asqueel.org/learn/07-fetch-and-export/) |
| 8. Optional: find the best buyer | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-08.ipynb) | [Lesson](https://asqueel.org/learn/07-best-buyer/) |
| 9. Writes and transactions | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-09.ipynb) | [Lesson](https://asqueel.org/learn/06-aggregations/) |
| 10. Python triggers | [Open in Colab](https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/lesson-10.ipynb) | [Lesson](https://asqueel.org/learn/10-python-triggers/) |

Sign in with a Google account to run these notebooks in Colab.
You can also download the notebooks and run them with local Jupyter (Python 3.11+).

## Verify the course

Use a disposable Python 3.12 virtual environment for these checks.

```sh
python -m pip install ipykernel nbclient nbformat
python scripts/check_course.py --execute
```

This runs each lesson in a fresh kernel and working directory, checks installed
versions and requires the final lesson assertions to pass. Add
`--downloads /path/to/downloads/notebooks` to check byte-for-byte parity with
a site export. The course pins are independent of the latest library releases.

© 2026 Softwell S.r.l. Licensed under Apache-2.0.
