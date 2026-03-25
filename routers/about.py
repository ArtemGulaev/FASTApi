from fastapi import APIRouter

router = APIRouter(prefix="/about", tags=["About"])

@router.get("/")
def about():
    return {
        "group": "ИСИТ-4111111111111",
        "last_name": "Гуляев",
        "first_name": "Артём",
        "middle_name": "Евгеньевич",
        "about": "Старый моряк и солдат с прескверным характером, который любит говорить всем правду в глаза, отчего и страдает"
    }