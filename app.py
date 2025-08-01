from flask import Flask, render_template, redirect, url_for, session, request

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

users = {}

@app.route('/')
def home():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('home.html', username=session.get('username'))

@app.route('/contact')
def contact():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('contact.html', username=session.get('username'))

@app.route('/about')
def about():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('about.html', username=session.get('username'))
@app.route('/bakery')
def bakery():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('bakery.html', username=session.get('username'))
@app.route('/cloud')
def cloud():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('cloud.html', username=session.get('username'))        

@app.route('/enroll', methods=['GET', 'POST'])
def enroll():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        use_gst = 'use_gst' in request.form
        coupon_code = request.form['coupon_code']
        # Process payment and enrollment
        return redirect('/payment-success')
    return render_template('enroll.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'username' in session:
        return redirect(url_for('home'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email in users and users[email]['password'] == password:
            session['username'] = users[email]['name']
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid email or password")
    
    return render_template('login.html')

@app.route('/signup', methods=['POST'])
def signup():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    mobile = request.form.get('mobile')
    
    if email in users:
        return render_template('login.html', error="Email already registered", show_signup=True)
    
    users[email] = {'name': name, 'password': password, 'mobile': mobile}
    session['username'] = name
    return redirect(url_for('home'))

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

app.config['TEMPLATES_AUTO_RELOAD'] = True
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

if __name__ == '__main__':
    app.run(debug=True)