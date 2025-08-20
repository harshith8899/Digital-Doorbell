from flask import Flask, render_template, request, redirect
import smtplib

app = Flask(__name__)

OWNER_EMAIL = "harshitsham8899@gmail.com"   # your email
OWNER_PASSWORD = "dxkc gqef wqny qszp"  # Gmail App Password

def send_email(subject, message):
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(OWNER_EMAIL, OWNER_PASSWORD)
            email_msg = f"From: {OWNER_EMAIL}\nTo: {OWNER_EMAIL}\nSubject: {subject}\n\n{message}"
            server.sendmail(OWNER_EMAIL, OWNER_EMAIL, email_msg.encode("utf-8"))
            print(f"✅ Email sent: {subject} -> {message}")
    except Exception as e:
        print("❌ Error sending email:", e)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        action = request.form.get("action")
        print("📩 FORM DATA:", request.form)  # Debugging

        if action == "ring":
            send_email("🚪 Doorbell Alert", "Someone rang the bell! 🔔")
        elif action == "delivery":
            send_email("📦 Delivery Alert", "A delivery person is at the door.")
        elif action == "note":
            note = request.form.get("note", "").strip()
            if note:
                send_email("✍️ Visitor Note", f"Message: {note}")
        return redirect("/")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
