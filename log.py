import sys
import os


# Parse a log line into a structured dictionary

def parse_log_line(log_line: str) -> dict:
    log_file = [
    {"timestamp": "2024-01-22 08:30:01", "level": "INFO", "message": "User logged in successfully."},
    {"timestamp": "2024-01-22 08:45:23", "level": "DEBUG", "message": "Attempting to connect to the database."},
    {"timestamp": "2024-01-22 09:00:45", "level": "ERROR", "message": "Database connection failed."},
    {"timestamp": "2024-01-22 09:15:10", "level": "INFO", "message": "Data export completed."},
    {"timestamp": "2024-01-22 10:30:55", "level": "WARNING", "message": "Disk usage above 80%."},
    {"timestamp": "2024-01-22 11:05:00", "level": "DEBUG", "message": "Starting data backup process."},
    {"timestamp": "2024-01-22 11:30:15", "level": "ERROR", "message": "Backup process failed."},
    {"timestamp": "2024-01-22 12:00:00", "level": "INFO", "message": "User logged out."},
    {"timestamp": "2024-01-22 12:45:05", "level": "DEBUG", "message": "Checking system health."},
    {"timestamp": "2024-01-22 13:30:30", "level": "INFO", "message": "Scheduled maintenance."}
]
    parts = log_line.split()
    
    if len(parts) < 4:
        return None
    
    timestamp = parts[0] + ' ' + parts[1]
    level = parts[2].upper()
    message = ' '.join(parts[3:])
    
    return {
        "timestamp": timestamp, 
        "level": level, 
        "message": message
    }
    


# Load logs from a file and return a list of structured log entries

def load_logs(file_path: str) -> list:
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File '{file_path}' not found.")
    
    logs = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            parsed = parse_log_line(line.strip())
            if parsed:
                logs.append(parsed)
            else:
               print(f"Warning: Skipping malformed log line: {line.strip()}")
    return logs


# Filter logs by a specific level (e.g., INFO, ERROR) and return the filtered list

def filter_logs_by_level(logs: list, level: str) -> list:
    level = level.upper()
    return list(filter(lambda log: log["level"] == level, logs))


# Count the number of logs for each level and return a dictionary with the counts

def count_logs_by_level(logs: list) -> dict:
    levels = {"INFO": 0, "ERROR": 0, "DEBUG": 0, "WARNING": 0}
    return{lvl: sum(1 for log in logs if log["level"] == lvl) for lvl in levels}


# Display the log counts in a formatted manner

def display_log_counts(log_counts: dict):
    print("\nLog Summary:")
    print("-" * 32)
    print(f"{'Level':<10} | Count")
    print("-" * 32)
    
    for level, count in log_counts.items():
        print(f"{level:<10} | {count}")
    print("-" * 32)
    

# Main function to execute the log analysis based on command-line arguments 
def main():
    if len(sys.argv) < 2:
        print("Usage: python log_analyzer.py <log_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    level_filter = sys.argv[2] if len(sys.argv) > 2 else None
    
    logs = load_logs(file_path)
    
    if level_filter:
        filtered = filter_logs_by_level(logs, level_filter)
        print(f"\nLogs with level '{level_filter.upper()}':")
        for log in filtered:
            print(f"  {log['timestamp']} - {log['message']}")
    else:
        counts = count_logs_by_level(logs)
        display_log_counts(counts)
        
        
if __name__ == "__main__":
    main()
    