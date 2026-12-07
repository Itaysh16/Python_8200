#In this file I will create functions that will parse the data from the file and organize each line into keys and values in a dictionary.
#I prefer doing it on two functions, one for parsing a single line and another for parsing the entire file. This way, I can easily test the line parser with sample lines before applying it to the whole file.
#First I import the tools that I need such as the regex module to help with parsing the log lines' and the collections module to help with counting the appearances of each item in the log file.
from collections import Counter
import re
# Use regex to find key-value pairs in the line
LOG_PATTERN = re.compile(
    r'^(?P<ip>\d+\.\d+\.\d+\.\d+)\s+\S+\s+\S+\s+'
    r'\[(?P<timestamp>[^\]]+)\]\s+'
    r'"(?P<method>[A-Z]+)\s+(?P<path>\S+)\s+[^"]+"\s+'
    r'(?P<status>\d+)\s+\S+'
    )
#The line reading function.
def parse_log_line(line: str) -> dict | None:
    """
    Parses a single log line and returns a dictionary with the extracted fields.
    If the line does not match the expected format, returns None."""
    match = LOG_PATTERN.search(line)
    if not match:
        return None
    entry = match.groupdict()
    for key in ['status']:
        entry[key] = int(entry[key])  # Convert status to integer
    return entry
#The file reading function.
def parse_log_file(file_path: str):
    """
    Parses a log file and uses yield to return each parsed entry.
    If a line does not match the expected format, it is skipped.""" 
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            entry = parse_log_line(line)
            if entry:
                yield entry
#The counting function.
def count_parameters(entries) -> dict[str, Counter]:
    """Counts log entries by ip, minute, timestamp, method, path, and status."""
    ip_counter = Counter()
    minute_counter = Counter()
    timestamp_counter = Counter()
    method_counter = Counter()
    path_counter = Counter()
    status_counter = Counter()
    for entry in entries:
        ip_counter[entry['ip']] += 1
        minute_key = entry['timestamp'][:17]  # Extract the minute part from the timestamp
        minute_counter[minute_key] += 1
        timestamp_counter[entry['timestamp']] += 1
        method_counter[entry['method']] += 1
        path_counter[entry['path']] += 1
        status_counter[entry['status']] += 1
    return {
        "ip": ip_counter,
        "minute": minute_counter,
        "timestamp": timestamp_counter,
        "method": method_counter,
        "path": path_counter,
        "status": status_counter
    }

if __name__ == "__main__":
    """
    Test the log parsing functions with sample lines and a sample log file."""
    sample_lines = [
        '192.168.1.15 - - [07/Dec/2026:14:01:10 +0200] "GET /home HTTP/1.1" 200 2048',
        '10.0.0.42 - - [07/Dec/2026:14:01:12 +0200] "GET /login HTTP/1.1" 200 1530',
        '203.0.113.88 - - [07/Dec/2026:14:01:15 +0200] "GET /admin HTTP/1.1" 403 312',
        '192.168.1.15 - - [07/Dec/2026:14:01:18 +0200] "POST /api/data HTTP/1.1" 500 512',
        '198.51.100.23 - - [07/Dec/2026:14:02:01 +0200] "GET /missing-page HTTP/1.1" 404 198',
    ]
    #Example of how to use the functions and print the results.
    print("   -------------------------------------------------- From sample lines ------------------------------------------------------------")
    for sample in sample_lines:
        print(parse_log_line(sample))
    
    print("\n")

    #Example of how to use the functions and print the results from a file.
    print("     -------------------------------------------------- From file ------------------------------------------------------------")
    for entry in parse_log_file("sample_access.log"):
        print(entry)

    print("\n")

    #Example of how to use the functions and print the results from counting parameters.
    print("   -------------------------------------------------- Count parameters ------------------------------------------------------------")
    counts = count_parameters(parse_log_file("sample_access.log"))
    print(f"IP counts: {counts['ip']}")
    print(f"Minute counts: {counts['minute']}")
    print(f"Timestamp counts: {counts['timestamp']}")
    print(f"Method counts: {counts['method']}")
    print(f"Path counts: {counts['path']}")
    print(f"Status counts: {counts['status']}")
