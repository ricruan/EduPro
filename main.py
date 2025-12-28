import uvicorn
from fastapi import FastAPI, Body
from Client.mysqlClient import MySQLClient
from db.custDb import CustomerVO, CustomerDb
from service.reportService import ReportService

app = FastAPI()


@app.post("/execute_sql")
async def read_root(sql:str= Body(..., embed=True)):
    result = MySQLClient().execute_sync(sql)
    return result


@app.post("/customer/insert")
async def insert_customer(customer: CustomerVO):
    return CustomerDb().insert_by_body(customer)

@app.post("/send_report")
async def send_report():
    return ReportService().analysis_report()

@app.get("/test")
async def test():
    return "ok!"


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)