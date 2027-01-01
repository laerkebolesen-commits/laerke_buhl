def analyze_api_events(b2b_api_events):
    """analyzes API-events for security related incidents.
    A counter for each is set to 0.
    A for-loop checks if the field "result" includes any of the three incidents,
    and ups the counter by +1 everytime an incident is identified. 
    Lastly the counters are assigned to a dictionary, and the dictionary is returned"""
    authentication_failed = 0
    authorization_failed = 0
    rate_limit_exceeded = 0
    for event in b2b_api_events:
        if event["result"] == "AUTHENTICATION_FAILED":
            authentication_failed += 1
        if event["result"] == "AUTHORIZATION_FAILED":
            authorization_failed += 1
        if event["result"] == "RATE_LIMIT_EXCEEDED":
            rate_limit_exceeded += 1

    analysis_result = {
        "authentication_failed": authentication_failed,
        "authorization_failed": authorization_failed,
        "rate_limit_exceeded": rate_limit_exceeded
    }

    return analysis_result

def analyze_linux_events(linux_events):
    """Analyzes linux events for securuty related incidents. 
    Counters are assigned to 0. 
    A for-loop checks if the field "process" includes any of the incidents
    The counter ups by +1 if the incidents occur.
    .lower() are used for the "message" to prevent messages including caps-lock
    The finished counters are assigned to a dictionary and returned for further handling"""
    failed_ssh_login = 0
    invalid_user = 0
    failed_sudo_authentication = 0

    for event in linux_events:
        if event["process"] == "sshd" and "Failed password" in event["message"]:
            failed_ssh_login += 1

        if event["process"] == "sshd" and "invalid user" in event["message"].lower():
            invalid_user += 1

        if event["process"] == "sudo" and ("authentication failure" in event["message"].lower() or "incorrect password attempts" in event["message"].lower()):
            failed_sudo_authentication += 1
                        

    analysis_result = {
    "failed_ssh_login": failed_ssh_login,
    "invalid_user": invalid_user,
    "failed_sudo_authentication": failed_sudo_authentication
    }
    return analysis_result

