from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# TEMP storage (for demo only)
users = {}

@app.route('/')
def home():
    return render_template('login.html')

# REGISTER
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        users[username] = password
        return redirect(url_for('home'))

    return render_template('register.html')

# LOGIN
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        return render_template('dashboard.html')
    else:
        return "❌ Invalid login"

# DASHBOARD
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)