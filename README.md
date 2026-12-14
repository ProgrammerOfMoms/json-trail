# JSON Trail
Which settings changed after a deployment? Compare two snapshots locally and see just the affected paths.

### Try it · Python 3.11+
```console
$ python trail.py before.json after.json
- "/room/fan"
+ "/room/light"
~ "/room/temp"
```

**+** added · **−** removed · **~** changed value or type

Each path is a JSON Pointer printed as a quoted string. The empty string means the root. Arrays compare by index, so inserting at the front can produce many changes. Added and removed branches appear once. Keys remain visible, even when values are hidden.

Run tests with `python -m unittest`.
