# Week 3
Turning the checker into a continuous monitor with logging, alerts and an ignore list.

**Usage**
```
python3 filewatch.py baseline   # save the current state of test_folder
python3 filewatch.py check      # one-time report against the baseline
python3 filewatch.py watch      # checks every 5 seconds until Ctrl+C
```

**What was added**
- `watch` takes a fresh snapshot every 5 seconds and compares it with the previous round, so one edit is reported once.
- Every change is logged with a timestamp to `filewatch.log` using the `logging` module.
- A red `ALERT` line is printed in the terminal when a change is detected.
- `ignore.json` holds patterns (for example `*.tmp`) that are matched against every part of a file's path with `fnmatch`.
- An unreadable file is logged as a warning and skipped, and the monitor keeps running.
- A locked file that was in the baseline is no longer reported as Deleted: a path is only reported as deleted if it is gone from the disk.
- Ctrl+C exits with a short message and no traceback.

**Checks I ran**
- Editing a file while `watch` ran produced one alert and one log entry, and the next round reported nothing.
- A file matching `*.tmp` was created while `watch` ran and was not reported, while a `.txt` file created at the same time was.
- A file locked with `chmod 000` produced a warning in the log, and the monitor kept running and kept checking the other files.
- A truly deleted file is still reported under Deleted.
- Ctrl+C exits cleanly.

**Errors I hit**
- A traceback on Ctrl+C because I had not saved the file after adding the `except`.
- `NameError: name 'folder' is not defined` in `pytest`, because `compare` called `still_missing(deleted, folder)` and `folder` only exists when the script runs directly.
- A stray `file2.txt.` (a typo in my `echo` command) that showed up under Added instead of the desired effect of modifying `file2.txt`.

**Code-review findings**
- `except` blocks that wrapped the whole loop would have ended the scan at the first bad file.
- A locked file was reported as Deleted, because it was skipped in the new snapshot.

**Stretch goal: signed baseline**
- `baseline` signs `baseline.json` with an HMAC (SHA-256) using a secret key in `baseline.key` and stores the signature in `baseline.sig`.
- `check` and `watch` verify the signature first and refuse to run if the baseline is missing, unsigned or modified.
- The key file is listed in `.gitignore` and is not in the repository. To run the tool after cloning, create your own key:
  `python3 -c "import secrets; print(secrets.token_hex(32))" > baseline.key`

Checks I ran for this:
- Appending a space to `baseline.json` made `check` print a warning and stop.
- `pytest` still passes.