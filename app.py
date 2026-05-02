from flask import Flask, redirect, render_template, request, url_for

from services.due_service import get_due_items
from services.reminder_service import add_reminder, delete_reminder, get_reminders
from services.weather_service import get_weather


app = Flask(__name__)


@app.route("/")
def index():
    """Render the dashboard home page."""
    due_items = get_due_items()
    reminders = get_reminders()
    weather = get_weather()
    return render_template(
        "index.html",
        due_items=due_items,
        reminders=reminders,
        weather=weather,
    )


@app.post("/add_reminder")
def add_reminder_route():
    """Add a reminder from the dashboard form."""
    reminder_text = request.form.get("reminder", "").strip()

    if reminder_text:
        add_reminder(reminder_text)

    return redirect(url_for("index"))


@app.post("/delete_reminder/<int:index>")
def delete_reminder_route(index):
    """Delete a reminder from the dashboard."""
    delete_reminder(index)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
