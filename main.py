import os

try:
    from dotenv import load_dotenv
    from fastapi import FastAPI
    from pydantic import BaseModel
    from supabase import create_client
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Missing dependencies. Use the project venv:\n"
        "  ./venv/bin/python -m pip install fastapi uvicorn supabase python-dotenv\n"
        "  ./venv/bin/python main.py"
    ) from exc

load_dotenv()

app = FastAPI()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

class Payload(BaseModel):
    id: int
    name: str | None = None


class SectionCreatePayload(BaseModel):
    name: str
    label: str
    group_id: int
    sort_order: int
    ispaid: bool = False
    isflaggable: bool = False


# @app.get("/test")
# def get_all():
#     response = supabase.table("test_table").select("*").execute()
#     return response.data

@app.get("/sections")
def get_all():
    response = supabase.table("dodda").select("*").execute()
    return response.data


# @app.post("/test")
# def create(data: Payload):
#     response = supabase.table("test_table") \
#         .insert({
#             "id": data.id,
#             "name": data.name
#         }) \
#         .execute()
#     return {"msg": "created", "data": response.data}


# @app.put("/test/{id}")
# def update(id: int, data: Payload):
#     response = supabase.table("test_table") \
#         .update({
#             "id": data.id,
#             "name": data.name
#         }) \
#         .eq("id", id) \
#         .execute()
#     if not response.data:
#         return {"msg": "not found", "data": []}
#     return {"msg": "updated", "data": response.data}


# @app.delete("/test/{id}")
# def delete(id: int):
#     response = supabase.table("test_table") \
#         .delete() \
#         .eq("id", id) \
#         .execute()
#     return {"msg": "deleted", "data": response.data}


@app.post("/sections")
def create_section(data: SectionCreatePayload):
    response = supabase.table("sections") \
        .insert({
            "name": data.name,
            "label": data.label,
            "group_id": data.group_id,
            "sort_order": data.sort_order,
            "ispaid": data.ispaid,
            "isflaggable": data.isflaggable
        }) \
        .execute()
    return {"msg": "section created", "data": response.data}




if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
