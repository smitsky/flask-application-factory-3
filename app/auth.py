from flask import Blueprint, render_template, request, redirect, url_for, flash

# We name the blueprint 'auth'
bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/')
def index():
    return render_template('auth/index.html')

@bp.route('/register')
def register():
    return render_template('auth/registration.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 1. Grab data from the form (matches the 'name' attribute in HTML)
        username = request.form.get('username')
        password = request.form.get('password')

        # 2. Hardcoded "database" check
        if username == 'admin' and password == 'secret123':
            # Success! Redirect to the home page
            return redirect(url_for('index'))
        else:
            # Failure! Show an error message
            flash('Invalid username or password')

    return render_template('auth/login.html')