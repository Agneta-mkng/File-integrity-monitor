# Week 2
Baseline and Change detection.
The baseline of the file hashes is saved and compare the folder against it to detect added,modified and deleted files.

**Usage**
```
python3 filewatch.py baseline   # saves the current state of test_folder to baseline.json
python3 filewatch.py check      # compares test_folder to the baseline and report changes
```

## What the script does
- `snapshot(folder)` walks the folder, including subfolders, and builds a dictionary of relative path to SHA-256 hash.
- `save_baseline` and `load_baseline` store and read that dictionary as `baseline.json`.
- `compare(old, new)` uses set operations on the paths to find added and deleted files, and compares hashes to find modified ones.
- `check` prints Added, Modified and Deleted in separate sections.

## How I tested it by hand

After running `baseline` once, I made each change in `test_folder` and ran `check` without saving a new baseline.

### Added a file

```
echo "new file" > test_folder/file_new.txt
python3 filewatch.py check
```
![Added file](screenshots/added.png)

### Modified a file
```
echo "extra text" >> test_folder/file1.txt
python3 filewatch.py check
```
![Modified file](screenshots/modified.png)

### Deleted a file
```
rm test_folder/file6.txt
python3 filewatch.py check
```
![Deleted file](screenshots/deleted.png)

## Checks I ran
- `check` straight after `baseline` reports no changes.
- Added, modified and deleted files were each reported in the correct section.
- A file in a subfolder is included, with a relative path as its key (for example `sub_folder/file7.txt`).
- `pytest` collected 5 tests using temporary folders (added, modified, deleted, unchanged, subfolder).


## Code-review findings (caught by reading the code, fixed before they caused problems)
- I called `hexdigest()` on a file path instead of on the result of `hash_file`.
- `save_baseline` and `load_baseline` used the open file instead of calling `json.dump` and `json.load`.
- `compare` used `/` on dictionaries instead of set differences, and referred to a function that doesn't exist.
- My first test expected file names from my real `test_folder`, but a test using `tmp_path` only contains the files it creates.
- Leftover test lines at the bottom of `main` would have printed after every command.

