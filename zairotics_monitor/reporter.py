def generate_report(status):
    print("\n===== SYSTEM REPORT =====")
    print("CPU Usage:", status["cpu"], "%")
    print("Memory Usage:", status["memory"], "%")
    print("Disk Usage:", status["disk"], "%")