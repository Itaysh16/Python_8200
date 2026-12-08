#In this project, I will create a Python script that analyzes web server access logs. The script will parse the log lines, count the occurrences of various parameters (like IP addresses, request methods, paths, and status codes), and generate a report. Additionally, it will detect suspicious IPs based on request bursts and error counts. The final report will be saved in a JSON format for easy consumption.
#First I import the tools that I need such as the regex module to help with parsing the log lines, collections module to help with counting the appearances of each item in the log file, json module to save the report in a JSON format, argparse module to allow the user to specify the log file and the number of top items to display, and sys module to handle errors and exit the program gracefully if the log file is not found.
from collections import Counter
import re
import json
import argparse
import sys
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


#The function to get the top n most common items from a Counter object.
def top_n(counter: Counter, n: int) -> list[tuple]:
    """Returns the top n most common items from a Counter object."""
    return counter.most_common(n)


#The function to print the top n items for every counted parameter in counts.
def print_top_items(counts: dict[str, Counter], n: int) -> None:
    """Prints the top n items for every counted parameter in counts."""
    for param_name, counter in counts.items():
        print(f"--- Top {n} {param_name} ---")
        for item, amount in top_n(counter, n):
            print(f"Item: {item} amount: {amount}")
        print("\n")


#The function to detect suspicious IPs based on request bursts and error counts.
def detect_suspicious_ips(entries, max_per_minute: int = 10, error_threshold: int = 3,) -> dict[str, list[str]]:
    """Detects suspicious IPs based on per-minute request bursts and error counts."""
    error_statuses = {401, 403, 404, 500}
    ip_minute_counter = Counter()
    ip_error_counter = Counter()
    for entry in entries:
        ip = entry["ip"]
        minute = entry["timestamp"][:17]

        ip_minute_counter[(ip, minute)] += 1

        if entry["status"] in error_statuses:
            ip_error_counter[ip] += 1
    
    suspicious: dict[str, list[str]] = {}

    for (ip, minute), count in ip_minute_counter.items():
        if count > max_per_minute:
            suspicious.setdefault(ip, []).append(f"Burst of {count} requests during {minute}")

    for ip, err_count in ip_error_counter.items():
        if err_count >= error_threshold:
            suspicious.setdefault(ip, []).append(
                f"{err_count} error responses (401/403/404/500)"
            )

    return suspicious


#The function to build a report dictionary containing the log file name, top n items for each parameter, and suspicious IPs.
def build_report(log_file: str, counts: dict[str, Counter], n: int, suspicious_ips: dict[str, list[str]]) -> dict:
    """Builds a report dictionary containing the log file name, top n items for each parameter, and suspicious IPs."""
    top_items: dict[str, list[dict]] = {}
    for param, counter in counts.items():
        top_items[param] = [
            {"item": item, "count": count} for item, count in top_n(counter, n)
        ]

    return {
        "log_file": log_file,
        "top_n": n,
        "top_items": top_items,
        "suspicious_ips": suspicious_ips,
    }


#The function to save the report dictionary to a JSON file.
def save_report_to_json(report: dict, output_path: str) -> None:
    """Saves the report dictionary to a JSON file."""
    with open(output_path, 'w', encoding='utf-8') as file:
        json.dump(report, file, indent=4, ensure_ascii=False)


#The function to parse command-line arguments for the log analyzer.
def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the log analyzer."""
    parser = argparse.ArgumentParser(
        description="Web server access log analyzer"
    )
    parser.add_argument(
        "log_file",
        help="Path to the access log file (e.g., sample_access.log)",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=3,
        help="Number of top items to display per parameter (default: 3)",
    )
    return parser.parse_args()


#The main function to run the log analysis pipeline from CLI arguments and export report.json.
def main() -> None:
    """Run the log analysis pipeline from CLI arguments and export report.json."""
    args = parse_args()

    if args.top <= 0:
        print("Error: --top must be greater than 0")
        sys.exit(1)
        
    try:
        entries = list(parse_log_file(args.log_file))
        counts = count_parameters(entries)
        suspicious_ips = detect_suspicious_ips(entries)
    except FileNotFoundError:
        print(f"Error: Log file not found -> {args.log_file}")
        sys.exit(1)

    report = build_report(args.log_file, counts, args.top, suspicious_ips)
    save_report_to_json(report, "sample_report.json")
    print(f"Report saved to sample_report.json (top={args.top})")



# The main block to test the functions with sample lines and a sample log file. Shortly, the print zone.
if __name__ == "__main__":
    main()


