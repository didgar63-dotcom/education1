from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import datetime
app=FastAPI(title='Didgar Backend (sample)')
class AnalyzeRequest(BaseModel): text:str; meta:dict=None
@app.get('/health')
def health(): return {'status':'ok','ts':datetime.datetime.utcnow().isoformat()}
@app.post('/analyze')
def analyze(req:AnalyzeRequest): return {'correct_option':'3','analysis_by_option':{'1':'دام','2':'نادرست','3':'درست','4':'ترکیب غلط'},'trap':'کلمه کلیدی','key_point':'نکته'}
@app.post('/upload-image')
def upload_image(file:UploadFile=File(...)): return {'status':'ok','message':'فایل دریافت شد (backend stub).'}
