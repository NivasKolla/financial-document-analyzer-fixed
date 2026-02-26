
from fastapi import FastAPI,File,UploadFile,Form
import os,uuid
from crewai import Crew,Process
from agents import financial_analyst
from task import analyze_financial_document
from worker import async_analysis
from database import cursor,conn

app=FastAPI()

def run_crew(query,file_path):
    crew=Crew(agents=[financial_analyst],tasks=[analyze_financial_document],process=Process.sequential)
    result=str(crew.kickoff({"query":query,"file_path":file_path}))
    cursor.execute("INSERT INTO analysis(query,result) VALUES(?,?)",(query,result))
    conn.commit()
    return result

@app.get("/")
def root():return{"msg":"ok"}

@app.post("/analyze")
async def analyze(file:UploadFile=File(...),query:str=Form(...)):
    os.makedirs("data",exist_ok=True)
    path=f"data/{uuid.uuid4()}.pdf"
    with open(path,"wb") as f:f.write(await file.read())
    return{"result":run_crew(query,path)}

@app.post("/analyze-async")
async def analyze_async_api(file:UploadFile=File(...),query:str=Form(...)):
    os.makedirs("data",exist_ok=True)
    path=f"data/{uuid.uuid4()}.pdf"
    with open(path,"wb") as f:f.write(await file.read())
    task=async_analysis.delay(query,path)
    return{"task_id":task.id}
