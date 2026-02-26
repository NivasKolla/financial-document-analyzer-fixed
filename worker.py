
from celery import Celery
from main import run_crew
celery=Celery("w",broker="redis://localhost:6379/0",backend="redis://localhost:6379/0")
@celery.task
def async_analysis(query,file_path):return run_crew(query,file_path)
