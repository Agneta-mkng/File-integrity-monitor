import hashlib
import pathlib
import json
import sys
import time
import logging
import fnmatch

logging.basicConfig(
    filename="filewatch.log",                 
    level=logging.INFO,            
    format="%(asctime)s %(levelname)s %(message)s"
)
RED = "\033[91m"
RESET = "\033[0m"

def hash_file(file_path):
    #creating the hash object
    hashed_data = hashlib.sha256()  

    with open(file_path,'rb') as file:
        received = file.read(4096)
        while received != b"":      
            hashed_data.update(received)
            received = file.read(4096)
        
    return hashed_data

def load_ignore(config_file):
    try:
        with open(config_file) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def is_ignored(key, patterns):
    parts = pathlib.PurePath(key).parts
    return any(fnmatch.fnmatch(part, pat) for pat in patterns for part in parts)

def snapshot(folder,ignore=()):
    result = {}
    for path in folder.rglob("*"):
        try:
            if path.is_file():                       
                key = str(path.relative_to(folder))
                if is_ignored(key,ignore):
                    continue                
                result[key] = hash_file(path).hexdigest()
    
        except OSError as e:
            logging.warning(f" [{e.errno}] : {e.strerror} on file {path}")

    return result


def save_baseline(snap, baseline_file):
    with open(baseline_file, "w") as f:
        json.dump(snap,f)

def load_baseline(baseline_file):
    with open(baseline_file) as f:
        return json.load(f)

def compare(old, new):
    added = set(new)-set(old)       
    deleted = set(old)-set(new)     
    modified = [p for p in set(old) & set(new) if old[p] != new[p]]  
    return added, deleted, modified

#This function checks if the file path exists but compare detects it as deleted as the file permissions do not allow the file to be read.
def still_missing(deleted, folder):
    gone = set()
    for p in deleted:
        if not (folder / p).exists():
            gone.add(p)
    return gone

def watch(baseline_file):
    old = load_baseline(baseline_file)
    #continously loop in order to monitor the files constantly
    while True:
        new = snapshot(folder,ignore_patterns)
        added, deleted, modified = compare(old, new)
        deleted = still_missing(deleted, folder)
        for title, items in (("Added", added), ("Modified", modified), ("Deleted", deleted)):           
            print(f"{title}:")
            if items:
                for p in sorted(items):
                    print(f"{RED}'ALERT' {title} : {p}{RESET}")
                    logging.info(f"{title} : {p}")
            else:
                print("  none")
        time.sleep(5)
        old = new #this ensures that for each round,the current round is compared with previous round so an edit is reported once during watch execution timeline.

if __name__ == "__main__" :

    folder = pathlib.Path("test_folder")
    baseline_file = "baseline.json"
    ignore_patterns = load_ignore("ignore.json")

    if len(sys.argv) !=2 or sys.argv[1] not in ("baseline", "check", "watch"):
        print("filewatch.py baseline check")
        sys.exit(1)

    if sys.argv[1] == "baseline":
        save_baseline(snapshot(folder,ignore_patterns), baseline_file)
        print("Baseline saved.")

    elif sys.argv [1] == "watch":
        try:
            print("Continuous monitoring")
            watch(baseline_file)
        
        except KeyboardInterrupt:
            print("The continuous monitor is exiting...")
        
    #if the command typed in is check
    else:
        old = load_baseline(baseline_file)
        new = snapshot(folder,ignore_patterns)
        added, deleted, modified = compare(old, new)
        deleted = still_missing(deleted, folder)
        for title, items in (("Added", added), ("Modified", modified), ("Deleted", deleted)):
            print(f"{title}:")
            if items:
                for p in sorted(items):
                    print(f"  {p}")
            else:
                print("  none")

    

        

    



