import smtplib
from email.message import EmailMessage
from flask import Flask, render_template, request

app = Flask(__name__)

# CONFIGURATION - Put your details here
MY_EMAIL = "israelolowo4@gmail.com"
MY_APP_PASSWORD = "qxcb lhkm faat tbtd" # The 16-char code from Google

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send_message():
    # 1. Capture data from HTML
    name = request.form.get('name')
    user_email = request.form.get('email')
    user_message = request.form.get('message')

    # 2. Create the Email
    msg = EmailMessage()
    msg.set_content(f"You have a new lead from your website!\n\nName: {name}\nEmail: {user_email}\nMessage: {user_message}")
    msg['Subject'] = f"New Website Lead: {name}"
    msg['From'] = MY_EMAIL
    msg['To'] = MY_EMAIL # This sends the notification TO YOU

    # 3. Connect to Gmail and Send
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(MY_EMAIL, MY_APP_PASSWORD)
            smtp.send_message(msg)
        return "<h1>Success! I'll be in touch soon.</h1>"
    except Exception as e:
        print(f"Error: {e}")
        return "<h1>Something went wrong. Please try again.</h1>"

if __name__ == '__main__':
    app.run(debug=True)