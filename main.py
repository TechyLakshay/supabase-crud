
# import os
# from datetime import datetime
# from dotenv import load_dotenv
# from fastapi import FastAPI, HTTPException
# from fastapi.encoders import jsonable_encoder
# from pydantic import BaseModel
# from supabase import create_client

# load_dotenv()

# SUPABASE_URL = os.getenv("SUPABASE_URL") 
# SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# if not SUPABASE_URL or not SUPABASE_KEY:
#     raise ValueError("Supabase credentials not found in .env")

# supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# app = FastAPI()



# # MODELS

# class GroupCreatePayload(BaseModel):
#     id: int
#     name: str | None = None
#     created_date: datetime


# class SectionCreatePayload(BaseModel):
#     id: int
#     created_at: datetime
#     name: str
#     label: str
#     ispaid: bool = False
#     isflaggable: bool = False
#     group_id: int
#     sort_order: int

# class SubSectionCreatePayload(BaseModel):
#     id: int
#     name: str
#     label: str
#     section_id: int
#     created_at: datetime
#     ispaid: bool




# # GROUPS


# @app.get("/groups")
# def get_groups():
#     response = supabase.table("groups").select("*").execute()
#     return response.data


# @app.post("/groups")
# def create_group(data: GroupCreatePayload):
#     try:
#         payload = jsonable_encoder(data.model_dump())
#         response = supabase.table("groups").insert(payload).execute()

#         if response.data is None:
#             raise HTTPException(status_code=400, detail=str(response))

#         return {"msg": "group created", "data": response.data}

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # SECTIONS


# @app.get("/sections")
# def get_sections():
#     response = supabase.table("sections").select("*").execute()
#     return response.data
 


# @app.post("/sections")
# def create_section(data: SectionCreatePayload):
#         payload = jsonable_encoder(data.model_dump())
#         response = supabase.table("sections").insert(payload).execute()
#         return {"msg": "section created", "data": response.data}

# #subsection

# @app.get("/subsection")
# def get_sections():
#     response = supabase.table("subsection").select("*").execute()
#     return response.data



# @app.post("/subsection")
# def create_section(data: SectionCreatePayload):
#         response = supabase.table("subsection").insert({
#             "name": data.name,
#             "label": data.label,
#             "group_id": data.group_id,
#             "sort_order": data.sort_order,
#             "ispaid": data.ispaid,
#             "isflaggable": data.isflaggable
#         }).execute()
#         return response.data



# # RUN

# if __name__ == "__main__":
#     import uvicorn
#     port = int(os.getenv("PORT", "8000"))
#     uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)


import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from datetime import datetime
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Supabase credentials not found in .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()


# =====================
# MODELS (No id field)


class GroupCreatePayload(BaseModel):
    id: int
    name: str | None = None
    created_date: datetime



class SectionCreatePayload(BaseModel):
    id: int
    created_at: datetime
    name: str
    label: str
    ispaid: bool = False
    isflaggable: bool = False
    group_id: int
    sort_order: int


class SubSectionCreatePayload(BaseModel):
    id: int
    name: str
    label: str
    section_id: int
    created_at: datetime
    ispaid: bool


# =====================
# GROUPS
# =====================

@app.get("/groups")
def get_groups():
    response = supabase.table("groups").select("*").execute()
    return response.data


@app.post("/groups")
def create_group(data: GroupCreatePayload):
    payload = jsonable_encoder(data.model_dump())
    response = supabase.table("groups").insert(payload).execute()

    if response.data is None:
        raise HTTPException(status_code=400, detail=str(response))

    return {"msg": "group created", "data": response.data}


# =====================
# SECTIONS
# =====================

@app.get("/sections")
def get_sections():
    response = supabase.table("sections").select("*").execute()
    return response.data


@app.post("/sections")
def create_section(data: SectionCreatePayload):
    payload = jsonable_encoder(data.model_dump())
    response = supabase.table("sections").insert(payload).execute()

    if response.data is None:
        raise HTTPException(status_code=400, detail=str(response))

    return {"msg": "section created", "data": response.data}


# =====================
# SUBSECTION
# =====================

@app.get("/subsection")
def get_subsections():
    response = supabase.table("subsection").select("*").execute()
    return response.data


@app.post("/subsection")
def create_subsection(data: SubSectionCreatePayload):
    payload = jsonable_encoder(data.model_dump())
    response = supabase.table("subsection").insert(payload).execute()

    if response.data is None:
        raise HTTPException(status_code=400, detail=str(response))

    return {"msg": "subsection created", "data": response.data}


# =====================
# RUN
# =====================

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)