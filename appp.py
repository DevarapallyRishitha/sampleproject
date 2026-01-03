

     # Task: User Registration flask application.
     # Date:
     # File Name: app.py

     # Author_Name: Write the developer’s name(M. Venkateswarl)

       # Import the Flask and OS python modules 
from flask import Flask,render_template
from flask import request,redirect,url_for
import os
appp=Flask(__name__)
@appp.route("/")
def home():
    return render_template('login.html')
@appp.route('/login', methods=['GET', 'POST']) 
def login():
     if request.method == 'POST': 
            name = request.form['name'] 
            email = request.form['email']
            password = request.form['password']
            # Store the user data in a database or file
            return render_template('Success.html')
if __name__ == "__main__":
          port = int(os.environ.get('PORT', 5000))
appp.run(debug=True, host='0.0.0.0', port=port)
