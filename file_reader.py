import fitz
import docx
def extract_text_from_pdf(pdf_path):
    try:
        with fitz.open(pdf_path) as doc:
            text_parts = []
            for page in doc:
                text_parts.append(page.get_text()) #butun metni birlesdirir  ,#page.get_text()--string kimi getirir
        return "\n".join(text_parts) #her seifenin metnlerini ayirir ve tek bir string kimi verir alt-alta
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return None        
    
def extract_text_from_doc(doc_path):
    try:
        doc=docx.Document(doc_path)
        text_parts=[]
        for para in doc.paragraphs:
            text_parts.append(para.text) #her paragrafın metnini goturur 
        return "\n".join(text_parts) #paraqraflari ayriir ve tek bir string kimi verir alt-alta  
    except Exception as e:
        print(f"Error extracting text from DOCX: {e}")
        return None  

def extract_text_from_txt(txt_path):
    try:
        with open(txt_path, 'r', encoding='utf-8') as file:
            return file.read() 
    except Exception as e:
        print(f"Error extracting text from TXT: {e}")
        return None
    
def  extract_file(file_path):  #file'in uzantisini yoxlayir ve ona gore metni goturur
    if file_path.endswith('.pdf'):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith('.docx'):
        return extract_text_from_doc(file_path)
    elif file_path.endswith('.txt'):
        return extract_text_from_txt(file_path)
    else:
        print("Unsupported file format.")
        return None    