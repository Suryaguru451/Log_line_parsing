def parse_log_line(log_line: str) -> dict | None:
    """
    Parses a single log line into a structured dictionary.

    The expected log format is: "TIMESTAMP [LOG_LEVEL] MESSAGE"
    Example: "2024-05-20T13:45:10Z [INFO] User 'alice' logged in successfully."

    Args:
        log_line: A string representing a single line from a log file.

    Returns:
        A dictionary containing the 'timestamp', 'log_level', and 'message'
        if the log line is valid, otherwise None.
    """
    
    log_dict = {}
    
    parts = log_line.split(' ')
    log_dict.update({"timestamp": parts[0]})
    log_dict.update({"log_level": parts[1]})
    log_dict.update({"message": ' '.join(parts[2:])})
    if not isinstance(log_line, str) or not log_line or len(parts) < 3:
        return None
    else:
        return (print(log_dict))

log_line = "2024-05-20T13:45:10Z [INFO] User 'alice' logged in successfully."
parse_log_line(log_line)
