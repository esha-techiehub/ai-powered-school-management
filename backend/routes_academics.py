from typing import List

from fastapi import APIRouter, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId

from .db import get_db
from .schemas import Announcement, Timetable, Result
from .auth_utils import get_current_user

router = APIRouter(prefix="/api", tags=["academics"])


@router.get("/announcements", response_model=List[Announcement])
async def list_announcements(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user=Depends(get_current_user),
):
    cursor = db["announcements"].find().sort("created_at", -1)
    items = []
    async for doc in cursor:
        items.append(Announcement(**doc, id=str(doc["_id"])))
    return items


@router.get("/timetable/me", response_model=List[Timetable])
async def get_my_timetable(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user=Depends(get_current_user),
):
    # For phase 1, use simple filter by role or class name if present later.
    cursor = db["timetables"].find()
    items = []
    async for doc in cursor:
        items.append(Timetable(**doc, id=str(doc["_id"])))
    return items


@router.get("/results/me", response_model=List[Result])
async def get_my_results(
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user=Depends(get_current_user),
):
    cursor = db["results"].find({"student_id": str(current_user.id)})
    items = []
    async for doc in cursor:
        items.append(Result(**doc, id=str(doc["_id"])))
    return items

