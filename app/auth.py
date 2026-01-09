from flask import Blueprint, render_template

# We name the blueprint 'auth'
bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/')
def index():
    return render_template('auth/index.html')

@bp.route('/register')
def register():
    return render_template('auth/registration.html')

@bp.route('/login')
def login():
    return render_template('auth/login.html')