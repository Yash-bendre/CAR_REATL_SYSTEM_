from flask import Flask,render_template,redirect,request,session,flash,Blueprint,url_for

auth_bp=Blueprint('auth',__name__)

USER_CREDIATIALS = {
    'username':'admin',
    'password': '1234'
}

@auth_bp.route('/login',methods=['GET','POST'])

def login():
    if request.method=='POST':
        username=request.form.get('username')
        password=request.form.get('password')
        
        if username==USER_CREDIATIALS['username'] and password==USER_CREDIATIALS['password']:
            session['user']=username
            flash('Login Successful','success')
            return redirect(url_for('car.Home'))   
        else:
            flash('Invalid Username Or Password','danger')
    return render_template('login.html')

@auth_bp.route('/logout')

def logout():
    session.pop('user',None)
    flash('Logged out','info')
    return redirect(url_for('auth.login'))
        
    