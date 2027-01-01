import re
from parsings import parsing_api_logs, parsing_linux_logs

linux_regex_pattern = re.compile(r"^[A-Z][a-z]{2} +\d{1,2} \d{2}:\d{2}:\d{2} [A-Za-z0-9-]+ [A-Za-z0-9-]+(?:\[\d+\])?: .*")
api_regex_pattern = re.compile(r"^timestamp=[^|]+\|client_id=[^|]+\|source_ip=[^|]+\|action=[^|]+\|request_id=[^|]+\|(?:order_id=[^|]+\|)?(?:product_id=[^|]+\|)?(?:quantity=[^|]+\|)?auth_status=[^|]+\|[^|\r\n]+(?:\|reason=[^|\r\n]+)?")

def processing_of_logs(lines):
    """Identifies log formats by checking if they match with Regex-patterns.
    If they match, they return either Linux- or B2B-API format.
    Invalid logs have been handled with try/except"""
    linux_events = []
    b2b_api_events = []

    for line in lines:
        line = line.strip()
        if line == "":
            continue
        log_format = finding_log_formats(line)

        if log_format == "API log":
            try:
                event = parsing_api_logs(line)
                if event == None:
                    print("Invalid API log")
                else:
                    b2b_api_events.append(event)

            except (ValueError, IndexError):
                print("Invalid API log")

        elif log_format == "linux log":
            try:
                event = parsing_linux_logs(line)

                if event == None:
                    print("Invalid Linux log")
                else:
                    linux_events.append(event)

            except (ValueError, IndexError):
                print("Invalid Linux log")

        else:
            print("invalid log")
    return linux_events, b2b_api_events


def finding_log_formats(line):
    """finds the logformat, and returns the format.
    If the logline doesn't match any Regex-pattern "unknown log format" will be returned"""
    if linux_regex_pattern.match(line):
        return "linux log"

    elif api_regex_pattern.match(line):
        return "API log"

    else:
        return "unknown log format"

def identifying_log_formats(lines):
    """identifies log-format by stripping log-lines at blankspace.
    Uses previous "finding_log_formats"'s return statement to return log-format as the variable:
    "log_format" for the rest of the application"""
    for line in lines:
        line = line.strip()
        log_format = finding_log_formats(line)
        if log_format != "unknown log format":
            return log_format

    return "unknown log format"