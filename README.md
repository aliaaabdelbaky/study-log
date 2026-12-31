# Study log

A small command-line study log. Needs Python 3.12; standard library only.

## Usage

```powershell
python study.py add "linear algebra" 1.5
```

```powershell
python study.py list
```

- `add <topic> <hours>` saves an entry with today's date. Put quotes around a topic that contains spaces. Hours must be a positive number.
- `list` prints all entries and the total hours.

## Files

All of these are next to `study.py` and listed in `.gitignore`.

- `log.json` holds the entries. It is created on the first `add`.
- `study.log` records every successful `add`, and every time `log.json` is found broken.
- `log.broken-<date>-<time>.json` is a broken `log.json` that was set aside.

## If log.json is broken

If `log.json` is not valid UTF-8 JSON, or is not a list of entries (each with a text `date`, a text `topic` and a numeric `hours`), it is renamed to `log.broken-<date>-<time>.json`, a warning names that file, and the command continues with an empty log. The content is not changed, so you can repair it by hand and copy the entries back.

## Tests

Tests need pytest. Each one runs a copy of `study.py` in a temporary folder, so your own log is not touched.

```powershell
python -m pytest
```
