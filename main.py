from fastapi import FastAPI,Request,UploadFile, File
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from file_reader import extract_file
from ollama_client import generate_section
from prompts import get_prompt, sections  
import os  

app=FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/")
def read_root(request:Request):
    return templates.TemplateResponse("index.html",{"request":request})


@app.post("/generate")
async def generate(request: Request, file: UploadFile = File(...)):
    # save uploaded file temporarily
    file_path = f"temp_{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # extract text
    extracted_text = extract_file(file_path)
    os.remove(file_path)  # delete temp file

    if not extracted_text:
        return {"error": "Failed to extract text"}

    
    results = {}
    for section_name in sections:
        prompt = get_prompt(section_name, extracted_text)
        results[section_name] = generate_section(prompt)

   
    return templates.TemplateResponse("result.html", {
        "request": request,
        "results": results
    })