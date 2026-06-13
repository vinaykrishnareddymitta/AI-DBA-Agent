from model import ask_ai


def security_check(sql):


    prompt=f"""

You are database security expert.

Analyze SQL.

Find:

SQL injection risks
Weak permissions
Data exposure


SQL:

{sql}


"""


    return ask_ai(prompt)