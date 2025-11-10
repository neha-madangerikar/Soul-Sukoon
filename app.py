from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime, timezone
from dotenv import load_dotenv
import pytz

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///soul_sukoon.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    journals = db.relationship('Journal', backref='user', lazy=True)

class Journal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter_by(email=email).first():
            flash('Email already exists')
            return redirect(url_for('register'))
        
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('emotions'))
        else:
            flash('Invalid email or password')
            
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/emotions')
@login_required
def emotions():
    return render_template('emotions.html')

@app.route('/recommendations/<emotion>')
@login_required
def recommendations(emotion):
    recommendations = {
        'happy': {
            'spotify': [
                '01khr3zMr3HJXHSWsrM1ia',  # Happy Hits!
                '5diXiyDAOJPn1Y8zrQUX41'   # Happy Pop
            ],
            'youtube': [
                'W7_lafxj8ok',  # Happy - Pharrell Williams
                'z-fJTXyLxlc'   # Happy Together - The Turtles
            ],
            'articles': [
                'https://www.healthline.com/health/how-to-be-happy',
                'https://positivepsychology.com/how-to-express-gratitude/#:~:text=Express%20your%20appreciation%20face%20to,everyone%20to%20feel%20the%20benefits'
            ]
        },
        'sad': {
            'spotify': [
                '5noZA872upZGtV9ikSdVom',  # Sad Hours
                '6MCCgJ0GlaEVfdAD01qSFM'   # Down in the Dumps
            ],
            'youtube': [
                'BloutcYWbJg',  # Dealing with Sadness
                '1oanOmN83fw'   # Meditation for Sadness
            ],
            'articles': [
                'https://jedfoundation.org/resource/how-to-cope-with-sadness-and-depressive-feelings/',
                'https://search.app/?link=https%3A%2F%2Fwww%2Etalkspace%2Ecom%2Fblog%2Fhow%2Dto%2Ddeal%2Dwith%2Dsadness%2F&utm_campaign=57165%2Dor%2Digacx%2Dweb%2Dshrbtn%2Diga%2Dsharing&utm_source=igadl%2Cigatpdl%2Csh%2Fx%2Fgs%2Fm2%2F5'
            ]
        },
        'frustration': {
            'spotify': [
                '6mssd1xf8QkUUfdQVMABfp',  # Life Sucks
                '3undQ3776KpFkkpNHWEv09'   # Stress Relief
            ],
            'youtube': [
                'uNmKzlh55Fo',  # Managing Frustration
                'HfsISCzokxs'   # Dealing with Frustration
            ],
            'articles': [
                'https://search.app/?link=https%3A%2F%2Fmhanational%2Eorg%2F18%2Dways%2Dcope%2Dfrustration&utm_campaign=57165%2Dor%2Digacx%2Dweb%2Dshrbtn%2Diga%2Dsharing&utm_source=igadl%2Cigatpdl%2Csh%2Fx%2Fgs%2Fm2%2F5',
                'https://www.verywellmind.com/ways-to-deal-with-frustration-3144543'
            ]
        },
        'anger': {
            'spotify': [
                '3AMTZJ1T8O0KRyCvEHXLBp',  # Anger Release
                '5tAIk2QuKEETLztlru61tI'   # Peaceful Piano
            ],
            'youtube': [
                'BsVq5R_F6RA',  # Anger Management Techniques
                'eWsBKQ_6L5M'   # Calming Meditation
            ],
            'articles': [
                'https://www.healthline.com/health/mental-health/how-to-control-anger',
                'https://www.verywellmind.com/anger-management-strategies-4178870'
            ]
        },
        'anxiety': {
            'spotify': [
                '2MP1egJOaASLH00fifr6SF',  # Anti-Anxiety
                '20iZBoFAga7CKvzIPSnTvo'   # Calm Down
            ],
            'youtube': [
                '1XCObQjSHIs',  # Anxiety Relief Meditation
                '7cqzSNgNo1M'   # Calming Anxiety
            ],
            'articles': [
                'https://www.mayoclinichealthsystem.org/hometown-health/speaking-of-health/tips-to-help-ease-anxiety',
                'https://www.verywellmind.com/manage-your-anxiety-2584184'
            ]
        },
        'stress': {
            'spotify': [
                '3QUe00yhp9mVVu5PFKFLoD',  # Stress Relief
                '52xaGwhoWW9tT6VcQ0A9Ou'   # Peaceful Meditation
            ],
            'youtube': [
                'oRQYaphAITI',  # Stress Management
                'z6X5oEIg6Ak'   # Stress Relief Meditation
            ],
            'articles': [
                'https://www.mayoclinic.org/healthy-lifestyle/stress-management/in-depth/stress-relievers/art-20047257',
                'https://www.verywellmind.com/tips-to-reduce-stress-3145195'
            ]
        }
    }
    return render_template('recommendations.html', emotion=emotion, content=recommendations.get(emotion.lower(), {}))

def utc_to_local(utc_dt):
    local_tz = pytz.timezone('Asia/Kolkata')  # Change this to your timezone
    local_dt = utc_dt.replace(tzinfo=timezone.utc).astimezone(local_tz)
    return local_dt

@app.route('/journal', methods=['GET', 'POST'])
@login_required
def journal():
    if request.method == 'POST':
        content = request.form.get('content')
        new_journal = Journal(content=content, user_id=current_user.id)
        db.session.add(new_journal)
        db.session.commit()
        
        flash('Journal entry saved successfully!')
        return redirect(url_for('journal'))
    
    # Get all journal entries for the current user
    journal_entries = Journal.query.filter_by(user_id=current_user.id).order_by(Journal.date.desc()).all()
    return render_template('journal.html', entries=journal_entries, convert_time=utc_to_local)

@app.after_request
def add_header(response):
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.route('/test-static')
def test_static():
    import os
    static_path = os.path.join(app.root_path, 'static', 'images')
    files = os.listdir(static_path)
    full_path = os.path.abspath(static_path)
    return f"""
    Path: {full_path}
    Files: {files}
    Working Directory: {os.getcwd()}
    Root Path: {app.root_path}
    """

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/games')
def games():
    return render_template('games.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True) 