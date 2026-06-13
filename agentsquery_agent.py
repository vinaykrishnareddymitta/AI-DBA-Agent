from model import ask_ai



def optimize_query(query):


    prompt=f"""

Act as SQL performance engineer.


Optimize this PostgreSQL query.


Find:

1. Slow operations
2. Missing indexes
3. Better query version


QUERY:

{query}


"""


    return ask_ai(prompt)