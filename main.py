from file_handling import get_file_path, log_file_reading
from processing_logs import processing_of_logs, identifying_log_formats
from database import create_database, save_linux_events, save_api_events, display_linux_events, display_api_events
from analysing import analyze_api_events, analyze_linux_events

log_file = get_file_path()
lines = log_file_reading(log_file)
file_format = identifying_log_formats(lines)
print(file_format)

if file_format == "unknown log format":
    """If the file_format returns 'unknown log format' an ERROR-message will print,
    and the application will stop"""
    print("ERROR: Log format could not be identified")
    exit()

linux_events, b2b_api_events = processing_of_logs(lines)

database_path = create_database()

save_linux_events(database_path, linux_events)
save_api_events(database_path, b2b_api_events)

if file_format == "linux log":
    """if the file format is linux logs, the command linux_analysis is used to
    print a security overview"""
    display_linux_events(database_path)
    linux_analysis = analyze_linux_events(linux_events)
    print("___LINUX LOG - SECURITY OVERVIEW___")
    print("   Failed SSH-logins: ", linux_analysis["failed_ssh_login"])
    print("   Invalid users: ", linux_analysis["invalid_user"])
    print("   Failed sudo authentications: ", linux_analysis["failed_sudo_authentication"])

elif file_format == "API log":
    """if the file format is API logs, the command api_analysis is used to
    print a security overview"""
    display_api_events(database_path)
    api_analysis = analyze_api_events(b2b_api_events)
    print("___API LOG - SECURITY OVERVIEW___")
    print("   Authentication failed: ", api_analysis["authentication_failed"])
    print("   Authorization failed: ", api_analysis["authorization_failed"])
    print("   Rate limit exceeded: ", api_analysis["rate_limit_exceeded"])

