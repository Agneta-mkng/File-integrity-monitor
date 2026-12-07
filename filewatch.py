import hashlib
import pathlib

def hash_file(file_path):
    #creating the hash object
    hashed_data = hashlib.sha256()  

    with open(file_path,'rb') as file:
        received = file.read(4096)
        while received != b"":      
            hashed_data.update(received)
            received = file.read(4096)
        
    return hashed_data

if __name__ == "__main__" :

    folder = pathlib.Path("test_folder")

    #Loop through the text files in the directory and hash them 
    # and check using is_file() whether the file exists
    for textFile in folder.iterdir():
        try:
            if textFile.is_file():
                result = hash_file(textFile)
                print(f"This is the hash value for {textFile.name}")
                print(result.hexdigest())
                print()
        except OSError as er:
            print(f"System error: {er.strerror}.\n Found in {textFile.name}")
        




