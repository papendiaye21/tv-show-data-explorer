# TV Show Data Explorer

A menu-driven Python program that loads TV show information from a CSV file and lets you search, compare and sort it. I built it as a programming project for CSC 110 (Fall 2025).

## Features

| Option | What it does |
| --- | --- |
| 1 | List all shows with a certain rating |
| 2 | Find the highest-scoring show released within a range of years |
| 3 | Search for a show by title (binary search, ignores case) |
| 4 | Compute the average score for a rating |
| 5 | List all shows that scored higher than a given show |
| 6 | Sort the shows by year and write them to `year-sorted-shows.csv` |
| 7 | Quit |

## Requirements

Python 3.6 or newer. No outside libraries.

## How to run

```bash
python3 projTVShows.py
```

When prompted, enter the name of your data file.

## Data file format

The data file is not included in this repository. The program expects a CSV with a header row, followed by one show per line:

```
Title,Rating,Year,Score
Example Show,TV-14,2015,82
Another Show,TV-MA,2019,90
```

- `Year` and `Score` must be whole numbers.
- Titles cannot contain commas.
- Rows must be in alphabetical order by title (ignoring case), because the title search uses binary search.

## How it works

- The data is stored in four parallel lists: titles, ratings, years and scores.
- Title lookup uses binary search on the sorted title list.
- Sorting by year uses selection sort on a list of indexes, so the original lists are not changed.
- Input is checked and re-prompted for menu choices, ratings and years, and file opening allows a limited number of retries.

## Known limitations

- Option 5 requires the title to be typed with exact capitalization.
- The year range requires two different years that both appear in the data.
