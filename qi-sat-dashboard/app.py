import os
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
from store import Store

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = "dev-secret"

store = Store()


@app.route('/', methods=['GET'])
def index():
    return redirect(url_for('get_rate'))


@app.route('/rate', methods=['GET'])
def get_rate():
    return render_template('rate.html')


@app.route('/rate', methods=['POST'])
def post_rate():
    visit_date = (request.form.get('visit_date') or '').strip()
    nurse = (request.form.get('nurse') or '').strip()
    physician = (request.form.get('physician') or '').strip()

    errors = []
    try:
        parsed_date = datetime.strptime(visit_date, '%Y-%m-%d').date()
    except Exception:
        errors.append('Invalid visit date')

    try:
        nurse_v = int(nurse)
        if not (1 <= nurse_v <= 5):
            raise ValueError()
    except Exception:
        errors.append('Nurse rating must be integer 1-5')

    try:
        physician_v = int(physician)
        if not (1 <= physician_v <= 5):
            raise ValueError()
    except Exception:
        errors.append('Physician rating must be integer 1-5')

    if errors:
        for e in errors:
            flash(e, 'error')
        return render_template('rate.html', visit_date=visit_date, nurse=nurse, physician=physician), 400

    submission = {'date': parsed_date.isoformat(), 'nurse': nurse_v, 'physician': physician_v}
    store.add_submission(submission)
    flash('Submission recorded', 'success')
    return redirect(url_for('get_rate'))


@app.route('/dashboard', methods=['GET'])
def dashboard():
    labels, nurse_averages, physician_averages = store.get_averages_by_date()
    return render_template('dashboard.html', labels=labels, nurse_averages=nurse_averages, physician_averages=physician_averages)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, port=port, host='127.0.0.1')
