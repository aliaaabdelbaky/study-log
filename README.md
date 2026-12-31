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

Entries are stored in `log.json`, next to `study.py`. The file is created on the first `add` and is listed in `.gitignore`.
