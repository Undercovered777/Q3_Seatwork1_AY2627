# MathSci Month
from pyscript import display, document


def account_authenticator(e):
    try:
        document.getElementById('result').innerHTML = " "
        username = document.getElementById('username').value.lower().strip()
        password = document.getElementById('password').value.strip()
        approve_user = 'student001'
        approve_password = 'Mathsci_month001'

        if username == "" or password == "":  # if user didn't fill out either of the textbox
            display('Please fill in both fields.', target='result')
        elif username == approve_user and password == approve_password:
            document.getElementById('result').innerHTML = f"Login Successful<br><a href='home.html'><button type='button'>Click here to proceed</button></a>"
        elif username == approve_user:
            display('Wrong password. Try again!', target='result')
        elif password == approve_password:
            display('Wrong username. Try again!', target='result')
        else:
            display('Wrong credentials! Try again you ', target='result')

    except Exception as err:
        # Anything unexpected
        display(f'Something went wrong: {err}', target='result')