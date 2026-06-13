from fastapi import FastAPI


from agents.schema_agent import analyze_schema
from agents.query_agent import optimize_query
from agents.security_agent import security_check
from agents.report_agent import generate_report


app=FastAPI()



@app.post("/analyze-schema")

def schema(schema:str):


    result=analyze_schema(schema)


    return {

    "Schema Analysis":

    result

    }





@app.post("/optimize-query")

def optimize(query:str):


    optimization=optimize_query(query)

    security=security_check(query)


    final=generate_report(
        optimization+security
    )



    return {

    "Optimization":

    optimization,


    "Security":

    security,


    "Report":

    final

    }