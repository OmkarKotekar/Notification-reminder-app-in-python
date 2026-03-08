import time
from plyer import notification

if __name__ == "__main__":
    while True:
        notification.notify(
            title = "**Drink Water",
            message = "Or else you will get illness",
            app_icon = "icon.ico",
            timeout = 60
        )
        time.sleep(1800)

#To run in background type pythonw.exe main.py in terminal
