from fastapi import APIRouter, UploadFile, File
import csv
import io
from openpyxl import load_workbook



router=APIRouter(prefix="/file",tags=["file"])

# Normal file upload

@router.post("/upload")
async def upload_file(file:UploadFile=File(...)):
    contents=await file.read()
    
    return{
        "filename":file.filename,
        "Size":len(contents)
    }
    
@router.post("/file-process")
async def file_read(file:UploadFile=File(...)):
    for line in file.file:
        print(line.decode())
    return {"status":"processed"}


@router.post("/file-streaming")
async def file_streaming(file:UploadFile=File(...)):
    stream=io.TextIOWrapper(file.file)
    reader=csv.DictReader(stream)
    for row in reader:
        print(row)
        
        
    return {"Mesage":"sales imported"}



@router.post("/excel-processing")
async def excel_processing(file:UploadFile=File(...)):
    wb=load_workbook(io.BytesIO(await file.read()))
    sheet=wb.active
    rows=[]
    for row in sheet.iter_rows():
        rows.append(row)
        
    return {"rows",rows}
    
    
    
