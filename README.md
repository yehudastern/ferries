# ferries

Prints the first and the last ferry of the day, for the board at the pier.

```
$ python3 harbour.py timetable.csv
$ python3 board.py timetable.csv
First ferry  06:40  pier 2
Last ferry   22:15  pier 1
```

- `harbour.py` asks the harbour office for the day's departures and writes them to a file.
- `board.py` reads that file and prints the board.

The office gives the departures only to those who have a key. On a laptop the key is in the file
`harbour.key`, which each of us keeps and nobody publishes. Elsewhere it is in the environment variable
`HARBOUR_KEY`.

The pipeline, `.github/workflows/board.yml`, makes the board on every push.
