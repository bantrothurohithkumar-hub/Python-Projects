from plyer import notification
import time

def send_notification(title, message):
    notification.notify(
        title = title,
        message = message,
        app_icon = None,  # You can add a path to a .ico file here
        timeout = 10,     # How many seconds the toast stays on screen
    )

if __name__ == "__main__":
    # Example: A reminder to drink water every 30 minutes
    print("Notifier started...")
    
    while True:
        send_notification(
            "Hydration Reminder!",
            "Hey! Take a break and drink some water. 💧"
        )
        
        # Wait for 1800 seconds (30 minutes)
        time.sleep(1800)