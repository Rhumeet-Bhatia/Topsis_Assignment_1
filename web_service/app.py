import os
import gc
from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message
from dotenv import load_dotenv
from topsis_rhumeet_102317171.topsis import compute_topsis, check_inputs

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'default_secret_for_dev')

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'rbhatia_be23@thapar.edu'
app.config['MAIL_PASSWORD'] = os.getenv('GMAIL_APP_PASSWORD')

mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    if 'file' not in request.files:
        flash("No file part")
        return redirect(request.url)

    file = request.files['file']
    weights = request.form.get('weights')
    impacts = request.form.get('impacts')
    email_id = request.form.get('email')

    if file.filename == '':
        flash("No selected file")
        return redirect(request.url)

    if file:
        if not os.path.exists(app.config['UPLOAD_FOLDER']):
            os.makedirs(app.config['UPLOAD_FOLDER'])

        input_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], f"result_{file.filename}")

        try:
            file.save(input_path)

            df, w, i = check_inputs(input_path, weights, impacts)
            compute_topsis(df, w, i, output_path)

            del df
            gc.collect()

            msg = Message(
                "Your TOPSIS Results",
                sender=app.config['MAIL_USERNAME'],
                recipients=[email_id]
            )
            msg.body = "Hello,\n\nPlease find the attached result file for your TOPSIS calculation."

            with app.open_resource(output_path) as fp:
                msg.attach("result.csv", "text/csv", fp.read())

            mail.send(msg)
            flash(f"Success! Result file has been emailed to {email_id}")

        except Exception as e:
            flash(f"Error during processing: {str(e)}")
            print(f"DEBUG ERROR: {e}")

        finally:
            if os.path.exists(input_path):
                os.remove(input_path)
            if os.path.exists(output_path):
                os.remove(output_path)

    return redirect(url_for('index'))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
