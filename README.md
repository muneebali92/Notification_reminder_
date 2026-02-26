# Desktop Reminder Notification

A simple Python script that sends periodic desktop notifications to keep you motivated. Perfect for reminders or small productivity boosts.

## Features

* Sends desktop notifications at regular intervals.
* Customizable message and notification title.
* Lightweight and easy to run.

## Requirements

* Python 3.x
* [`plyer`](https://pypi.org/project/plyer/) library for desktop notifications

Install dependencies using pip:

```bash
pip install plyer
```

## Usage

1. Clone or download this repository.
2. Open the script `reminder.py` (or your file name) in a Python environment.
3. Run the script:

```bash
python reminder.py
```

4. The script will display a desktop notification every 7 seconds with the message: "Keep It Up Man!"
5. Check your console for "Reminder sent!" confirmation.

## Customization

* Change the `title` and `message` parameters in the script to suit your reminders.
* Adjust the interval by modifying the `time.sleep(7)` value (in seconds).

```python
time.sleep(10)  # Waits 10 seconds instead of 7
```

## License

This project is open-source and available under the MIT License.
