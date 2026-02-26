from plyer import notification
import time

while True:
    time.sleep(7)
    notification.notify(
        title='Reminder',
        message='Keep It Up Man!',
    )
    print("Reminder sent!")
