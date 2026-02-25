from fastapi import FastAPI , Query, Path , Form
from pydantic import BaseModel, Field, EmailStr, constr, conint
from typing import List, Optional
from datetime import date
import re

app=FastAPI()

# @app.get("/")
# def display():
#     return "welocome you sucessfully created route"

emp={
  "employees": [
    {
      "id": 1,
      "firstName": "John",
      "lastName": "Doe",
      "email": "john.doe@company.com",
      "phone": "+1-555-0123",
      "position": "Software Engineer",
      "department": "Engineering",
      "salary": 85000,
      "hireDate": "2022-03-15",
      "isActive": True,
      "address": {
        "street": "123 Main St",
        "city": "New York",
        "state": "NY",
        "zipCode": "10001"
      }
    },
    {
      "id": 2,
      "firstName": "Jane",
      "lastName": "Smith",
      "email": "jane.smith@company.com",
      "phone": "+1-555-0124",
      "position": "Product Manager",
      "department": "Product",
      "salary": 95000,
      "hireDate": "2021-07-20",
      "isActive": True,
      "address": {
        "street": "456 Oak Ave",
        "city": "San Francisco",
        "state": "CA",
        "zipCode": "94102"
      }
    },
    {
      "id": 3,
      "firstName": "Michael",
      "lastName": "Johnson",
      "email": "michael.j@company.com",
      "phone": "+1-555-0125",
      "position": "HR Manager",
      "department": "Human Resources",
      "salary": 75000,
      "hireDate": "2020-01-10",
      "isActive": False,
      "address": {
        "street": "789 Pine Rd",
        "city": "Austin",
        "state": "TX",
        "zipCode": "73301"
      }
    }
  ]
}
##path parameter
# @app.get("/display/{id}")
# def view(id:int):
#     for i in emp["employees"]:
#         if i["id"]==id:
#             return i

##quary parameter
# @app.get("/dis")
# def view(id:int):
#     for i in emp["employees"]:
#         if i["id"]==id:
#             return i
    

##pydantic model
# class Address(BaseModel):
#     street: str
#     city: str
#     state: str
#     zipCode: str


# class Employee(BaseModel):
#     id: int
#     firstName: str= Field(min_length=2, max_length=50,pattern="^[A-Za-z]+$")
#     lastName: str= Field(min_length=2, max_length=50,pattern="^[A-Za-z]+$")
#     email: str
#     phone: Optional[str] = None
#     position: Optional[str] = None
#     department: Optional[str] = None
#     salary: Optional[int] = None
#     hireDate: Optional[date] = None
#     isActive: Optional[bool] = True
#     address: Optional[Address] = None


# @app.post("/add_employee")
# def view(data: Employee):
#     emp["employees"].append(data.model_dump())
#     return {"message": "Employee added successfully", "employee": data}

# @app.get("/employees")
# def get_employees():
#     return emp["employees"]

from fastapi import Query
# @app.get("/show")
# def show(id:int = Query(ge=1,le=100)):
#     for i in emp["employees"]:
#         if i["id"]==id:
#             return i
#     return {"message": "Employee not found"}

from fastapi import Path

# @app.get("/search/{id}")
# def search(id: int= Path(ge=1, le=100)):
    # for i in emp["employees"]:
    #     if i["id"]==id:
    #         return i
    # return {"message": "Employee not found"}

from fastapi import Form
## Form using api 
# @app.post("/submit")
# def submit_form(
#     name: str = Form(...),
#     email: str = Form(...),
#     rating: int = Form(..., ge=1, le=5)
# ):
#     return {
#         "status": "Success",
#         "name": name,
#         "email": email,
#         "rating": rating
#     }


from fastapi import UploadFile, File
##file upload using api
# @app.post("/upload")
# async def upload_file(file: UploadFile = File(...)):
    # content= await file.read()
    # try :
    #     text_p=content.decode("utf-8")[:200]
    # except Exception as e:
    #     text_p="Error decoding file content"
    # return {
    #     "filename": file.filename,
    #     "content_type": file.content_type,
    #     "size": len(content),
    #     "text_preview": text_p

    # }
    
import fitz
## pdf upload using api and extract text from it
# @app.post("/upload")
# async def extract_text_from_pdf(file: UploadFile= File(...)):
#   content= await file.read()
#   doc = fitz.open(stream=content, filetype="pdf")
#   pages = []
#   for page in doc:
#     text = page.get_text("text")
#     pages. append(text)
#   doc.close()
#   return "\n\n". join(pages)

from fastapi import HTTPException

# @app.post("/multiplepdf")
# async def extract_text_from_pdf(files: List[UploadFile] = File(...)):

#     all_text = []

#     for file in files:

#         if not file.filename.endswith(".pdf"):
#             raise HTTPException(status_code=400, detail="Only PDF files are allowed")

#         try:
#             content = await file.read()
#             doc = fitz.open(stream=content, filetype="pdf")

#             pages = []
#             for page in doc:
#                 pages.append(page.get_text("text"))

#             doc.close()

#             all_text.append({
#                 "filename": file.filename,
#                 "text": "\n\n".join(pages)
#             })

#         except Exception as e:
#             raise HTTPException(status_code=500, detail=f"Error processing {file.filename}: {str(e)}")

#     return {"files": all_text}

##session
from fastapi import Response,Cookie
import uuid
from datetime import datetime,timedelta
# couname="admin"
# copass="1234"

# sessions={}
# time=10

# @app.post("/login")
# def login(uname:str ,upa:str,res: Response):
#     if uname == couname and upa== copass:
#         sid=str(uuid.uuid4())
#         curr_time=datetime.now()
#         exp_time=curr_time+timedelta(seconds=time)
#         sessions[sid]={"username":uname,"exp_time":exp_time}
#         res.set_cookie(key="sid",value=sid,httponly=True,max_age=time)
#         return {"message": "login success"}
#     else:
#         raise HTTPException(status_code=401,detail="invalied user")

# @app.get("/home")
# def home(sid: Optional[str]=Cookie(None)):
#     if sid is None and sid not in sessions:
#         raise HTTPException(status_code=401,detail="not Authonticated")
#     session_data=sessions[sid]
#     if session_data["exp_time"]<datetime.now():
#         sessions.pop(sid)
#     return {"data":sessions}

# #request limit 
from fastapi import Request
# req_counter={}
# req_limit=5
# @app.get("/requestlimit")
# def get_request(request:Request):
#     cliend_ip=request.client.host
#     req_counter[cliend_ip]=req_counter.get(cliend_ip,0)+1
#     if req_counter[cliend_ip]>req_limit:
#         raise HTTPException(status_code=429,detail="Too may request. your req limited reached")
#     return {"message":f"Request {req_counter[cliend_ip]} successful"}
    
 