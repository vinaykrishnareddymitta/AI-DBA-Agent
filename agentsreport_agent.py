from model import ask_ai


def generate_report(result):


    prompt=f"""

Generate DBA optimization report:


{result}


"""


    return ask_ai(prompt)