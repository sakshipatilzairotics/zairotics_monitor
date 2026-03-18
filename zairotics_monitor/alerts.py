def check_alerts(status):

    if status["cpu"] > 80:
        return "⚠ High CPU Usage"

    if status["memory"] > 80:
        return "⚠ High Memory Usage"

    if status["disk"] > 90:
        return "⚠ High Disk Usage"
    else:
        return "✔ System Healthy"



