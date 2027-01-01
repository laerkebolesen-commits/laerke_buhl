def parsing_api_logs(line):
    """parses API-logs with different conditions. 
    the log lines are split at "|" and assigned to the variable "api_fields".
    Every field is assigned to "None" to handle missing or optinal log data.
    A for-loop checks the log lines for fields, and splits them at "=".
    Valid results are handled, and blankspaces will return None.
    Lastly the fields are assigned to a Dictionary and returned for further handling"""
    api_fields = line.split("|")

    timestamp = None
    client_id = None
    source_ip = None
    action = None 
    request_id = None
    auth_status = None
    result = None
    #obligatoriske felter

    order_id = None
    product_id = None
    quantity = None
    reason = None
    #valgfrie felter

    for field in api_fields:
        if field.startswith("timestamp="):
            timestamp = field.split("=", 1)[1]
        
        elif field.startswith("client_id="):
            client_id = field.split("=", 1)[1]

        elif field.startswith("source_ip="):
            source_ip = field.split("=", 1)[1]

        elif field.startswith("action="):
            action = field.split("=", 1)[1]

        elif field.startswith("request_id="):
            request_id = field.split("=", 1)[1]

        elif field.startswith("auth_status="):
            auth_status = field.split("=", 1)[1]

        elif field.startswith("result="):
            result = field.split("=", 1)[1]

        elif field.startswith("order_id="):
            order_id = field.split("=", 1)[1]

        elif field.startswith("product_id="):
            product_id = field.split("=", 1)[1]

        elif field.startswith("quantity="):
            quantity = field.split("=", 1)[1]

        elif field.startswith("reason="):
            reason = field.split("=", 1)[1]

    if timestamp == None or timestamp == "":
        return None

    if client_id == None or client_id == "":
        return None

    if source_ip == None or source_ip == "":
        return None

    if action == None or action == "":
        return None

    if request_id == None or request_id == "":
        return None

    if auth_status == None or auth_status == "":
        return None

    if result == None or result == "":
        return None

    valid_actions = ["CREATE_ORDER", "GET_ORDER_STATUS", "CANCEL_ORDER"]
    if action not in valid_actions:
        return None

    valid_auth_status = ["AUTHENTICATED", "FAILED"]
    if auth_status not in valid_auth_status:
        return None

    valid_results = ["SUCCESS", "NOT_FOUND", "SERVER_ERROR", "AUTHENTICATION_FAILED", "AUTHORIZATION_FAILED", "INVALID_REQUEST", "RATE_LIMIT_EXCEEDED"]
    if result not in valid_results:
        return None

    if quantity != None:
        try:
            quantity = int(quantity)
        except ValueError:
            pass

    event = {
        "timestamp": timestamp,
        "client_id": client_id,
        "source_ip": source_ip,
        "action": action,
        "request_id": request_id,
        "auth_status": auth_status,
        "result": result,
        "order_id": order_id,
        "product_id": product_id,
        "quantity": quantity,
        "reason": reason
    }
    return event

def parsing_linux_logs(line):
    """parses linux logs with different conditions. 
    Log-lines are split at blankspace and assigned to the variable "linux_fields".
    The field "day" is converted to integer, and words in "message" are joined to one field value.
    an if-statement handles optional PID-messages ([]). PID is converted to integer.
    Valid month-values are assigned to a variable.
    Valid day-values are assigned to a variable.
    Valid time-values are assigned to a variable and handled.
    The linux-fields are assigned to a dictionary and returned for further handling """
    linux_fields = line.split()

    month = linux_fields[0]
    day = int(linux_fields[1])
    time = linux_fields[2]
    hostname = linux_fields[3]
    process = linux_fields[4].strip(":")
    message = " ".join(linux_fields[5:]) 

    if "[" in process:
        process_parts = process.split("[")
        process = process_parts[0]
        pid = int(process_parts[1].strip("]"))
    else:
        pid = None 

    valid_months = ["Jan", "Feb", "Mar", "Apr",
                "May", "Jun", "Jul", "Aug",
                "Sep", "Oct", "Nov", "Dec"]

    if month not in valid_months:
        return None

    if day < 1 or day > 31:
        return None
    #denne If statement bruges til at kunne identificere ugyldige logs - variablen "day" kan kun gå fra 1-31 ellers er log-datoen ugyldig. 

    time_parts = time.split(":")

    hour = int(time_parts[0])
    minute = int(time_parts[1])
    second = int(time_parts[2])

    if hour < 0 or hour > 23:
        return None

    if minute < 0 or minute > 59:
        return None

    if second < 0 or second > 59:
        return None

    if message == "":
        return None

    event = {
    "month": month,
    "day": day,
    "time": time,
    "hostname": hostname,
    "process": process,
    "pid": pid,
    "message": message
    }

    return event