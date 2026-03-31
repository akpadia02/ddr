from fastapi import APIRouter, UploadFile, File
from typing import List
import os

from app.services.extractor import extract_data
from app.services.processor import process_data
from app.services.llm_service import generate_ddr
from app.services.report_builder import build_html
from app.services.pdf_generator import generate_pdf

router = APIRouter()

@router.post("/generate-ddr")
async def generate_ddr_api(files: List[UploadFile] = File(...)):
    
    raw_data = await extract_data(files)
    structured_data = process_data(raw_data)
    
    ddr_text = generate_ddr(structured_data)
    
    html = build_html(ddr_text)
    
    pdf_path = generate_pdf(html)
    
    return {"message": "DDR Generated", "pdf_path": pdf_path}