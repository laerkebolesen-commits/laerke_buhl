from pathlib import Path

def get_file_path():
    """Asks for a file-path via "input".
     a While-loop will keep asking for an input, if an unknown file-path is inserted.
      an if-statement "if log_file.is_file()" checks if the inserted file-path exists.
      The existing file-path will be returned as the variable "log_file" for further handling"""
    while True:
        input_file_path = input("Enter path to log-files: ")
        log_file = Path(input_file_path)
        if log_file.is_file():
            return log_file
        else:
            print("FILE-PATH UNKNOWN")
            continue


def log_file_reading(log_file):
    """Reads the log-file with open (that makes it close immediately after reading).
    It's being read with encoding="utf-8" 
    file.readlines reads the lines of the logfile and lines are assigned to the variable "lines" 
    "lines" are returned for further handling"""
    try:
        with open(log_file, "r", encoding="utf-8") as file:
            lines = file.readlines()
            return lines
    except FileNotFoundError:
        print("ERROR: File not found")
        return None





    