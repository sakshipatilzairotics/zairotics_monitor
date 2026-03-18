def send_notification(data):
    print("Notification sent:", data)

def save_log(data):
    print("Log saved:", data)
    

def send_notification(data):
    print("Notification: User logged in:", data["user"])

def save_log(data):
    print("Log: Login recorded for", data["user"])

def security_check(data):
    print("Security check completed for", data["user"])