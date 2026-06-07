from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')
@app.route('/attendance')
def attendance():
    return render_template('attendance.html')

@app.route('/assignments')
def assignments():
    return render_template('assignments.html')

@app.route('/notes')
def notes():
    return render_template('notes.html')

@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')
@app.route('/quiz')
def quiz():
    return render_template('quiz.html')
if __name__ == '__main__':
    app.run(debug=True)