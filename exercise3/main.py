import sys


def parse_log_line(line: str) -> dict:
    date, time, level, *args = line.strip().split()

    log = {"date": date,
           "time": time,
           "level": level,
           "notification": " ".join(args)}
    
    return log

def load_logs(path) -> list:
    try:
        list_dicts_logs = []

        with open(path, "r", encoding="utf-8") as file:
            list_line_logs = file.readlines()

        for line in list_line_logs:
            log = parse_log_line(line)
            list_dicts_logs.append(log)

        return list_dicts_logs
    
    except FileNotFoundError:
        return ("File not found")
    
def count_logs_by_level(logs: list) -> dict:
    counts = {"INFO": 0,
              "DEBUG": 0,
              "ERROR": 0,
              "WARNING": 0}
    
    for log in logs:
        counts[log["level"]] += 1

    return counts

def filter_logs_by_level(logs: list, level: str) -> list:
    filter_logs_list = []

    for log in logs:
        if log["level"] == level:
            filter_logs_list.append(log)

    return filter_logs_list

def display_log_counts(counts: dict):
    print(f"""Рівень логування | Кількість
-----------------|----------
INFO             | {counts["INFO"]}
DEBUG            | {counts["DEBUG"]}
ERROR            | {counts["ERROR"]}
WARNING          | {counts["WARNING"]}
""")

def main():
    if len(sys.argv) < 2 and len(sys.argv) > 3:
        print("Incorrect number of arguments")
        return None
    
    list_logs = load_logs(sys.argv[1])
    counts = count_logs_by_level(list_logs)
    display_log_counts(counts)

    if len(sys.argv) == 3:
        filter_logs_list = filter_logs_by_level(list_logs, sys.argv[2].upper())
        print(f"Деталі логів для рівня '{sys.argv[2].upper()}':")
        for log in filter_logs_list:
            print(f"{log["date"]} {log["time"]} - {log["notification"]}")

if __name__ == "__main__":
    main()