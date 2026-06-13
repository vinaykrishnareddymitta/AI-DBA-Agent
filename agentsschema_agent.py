from model import ask_ai



def analyze_schema(schema):


    prompt=f"""

You are PostgreSQL DBA.

Analyze database schema.

Check:

- Normalization
- Relationships
- Primary keys
- Foreign keys
- Improvements


SCHEMA:

{schema}


"""


    return ask_ai(prompt)