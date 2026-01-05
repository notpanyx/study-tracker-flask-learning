from flask import Flask, render_template, redirect, url_for, request
from flask_wtf import FlaskForm
from wtforms import StringField, DateField
from wtforms.fields.choices import SelectField
from wtforms.fields.simple import SubmitField
from wtforms.validators import DataRequired
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'randomfjsdfjsdfjsdfknspfj30fds'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///studyingg.db'
db = SQLAlchemy(app)

class Form(FlaskForm):
    day = DateField('date', validators=[DataRequired()] )
    subject = StringField('subject', validators=[DataRequired()])
    hours = StringField('Hours', validators=[DataRequired()])
    submit = SubmitField('Submit')

class Study(db.Model):
    id = db.Column('student_id', db.Integer, primary_key=True)
    day = db.Column('Day', db.String)
    subject = db.Column('Subject', db.String)
    hours = db.Column('Hours', db.String)

with app.app_context():
    db.create_all()



@app.route('/')
def home():
    form = Form()
    return render_template('index.html', form=form)

@app.route('/add_to_db', methods=['POST'])
def add_to_db():
    day = request.form.get('day')
    subject = request.form.get('subject')
    hours = request.form.get('hours')
    new_day = Study(day=day, subject=subject, hours=hours)
    db.session.add(new_day)
    db.session.commit()
    return '<h1> Success </h1>'

if __name__ == '__main__':
    app.run(debug=True)