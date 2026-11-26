# Conferences

The page **[Conferences 2027](https://simulaneurotech.github.io/conferences.html)**:
conferences, workshops and partnering meetings from December 2026 to the end
of 2027 in the centre's fields, with their submission deadlines.

## Usage

Python 3, standard library only. Run from this folder:

```sh
python3 build.py   # writes ../site/conferences.html
```

| File | Contents |
|---|---|
| `events.py` | The events, checked by hand on their own websites; `CHECKED` is the date |
| `template.html` | Page template |
| `build.py` | Builds the page |

To update, edit `events.py`, set `CHECKED` to the date, and rebuild. The page
greys out deadlines that have passed by itself.
