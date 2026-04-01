from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_potty_sessions(request: Request, db: Session):

    query = db.query(models.PottySessions)

    potty_sessions_all = query.all()
    potty_sessions_all = (
        [new_data.to_dict() for new_data in potty_sessions_all]
        if potty_sessions_all
        else potty_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"potty_sessions_all": potty_sessions_all},
    }
    return res


async def get_rewards(request: Request, db: Session):

    query = db.query(models.Rewards)

    rewards_all = query.all()
    rewards_all = (
        [new_data.to_dict() for new_data in rewards_all] if rewards_all else rewards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_all": rewards_all},
    }
    return res


async def get_rewards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))

    rewards_one = query.first()

    rewards_one = (
        (
            rewards_one.to_dict()
            if hasattr(rewards_one, "to_dict")
            else vars(rewards_one)
        )
        if rewards_one
        else rewards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_one": rewards_one},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_children(request: Request, db: Session):

    query = db.query(models.Children)

    children_all = query.all()
    children_all = (
        [new_data.to_dict() for new_data in children_all]
        if children_all
        else children_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"children_all": children_all},
    }
    return res


async def get_children_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Children)
    query = query.filter(and_(models.Children.id == id))

    children_one = query.first()

    children_one = (
        (
            children_one.to_dict()
            if hasattr(children_one, "to_dict")
            else vars(children_one)
        )
        if children_one
        else children_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"children_one": children_one},
    }
    return res


async def post_children(
    request: Request,
    db: Session,
    raw_data: schemas.PostChildren,
):
    owner_id: Union[int, float] = raw_data.owner_id
    name: str = raw_data.name
    mascot_type: str = raw_data.mascot_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "owner_id": owner_id,
        "mascot_type": mascot_type,
        "created_at_dt": created_at_dt,
    }
    new_children = models.Children(**record_to_be_added)
    db.add(new_children)
    db.commit()
    db.refresh(new_children)
    children_inserted_record = new_children.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"children_inserted_record": children_inserted_record},
    }
    return res


async def get_caregivers(request: Request, db: Session):

    query = db.query(models.Caregivers)

    caregivers_all = query.all()
    caregivers_all = (
        [new_data.to_dict() for new_data in caregivers_all]
        if caregivers_all
        else caregivers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"caregivers_all": caregivers_all},
    }
    return res


async def get_caregivers_child_id(
    request: Request, db: Session, child_id: Union[int, float]
):

    query = db.query(models.Caregivers)
    query = query.filter(and_(models.Caregivers.child_id == child_id))

    caregivers_one = query.first()

    caregivers_one = (
        (
            caregivers_one.to_dict()
            if hasattr(caregivers_one, "to_dict")
            else vars(caregivers_one)
        )
        if caregivers_one
        else caregivers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"caregivers_one": caregivers_one},
    }
    return res


async def post_caregivers(
    request: Request,
    db: Session,
    raw_data: schemas.PostCaregivers,
):
    child_id: Union[int, float] = raw_data.child_id
    user_id: Union[int, float] = raw_data.user_id

    record_to_be_added = {"user_id": user_id, "child_id": child_id}
    new_caregivers = models.Caregivers(**record_to_be_added)
    db.add(new_caregivers)
    db.commit()
    db.refresh(new_caregivers)
    caregivers_inserted_record = new_caregivers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"caregivers_inserted_record": caregivers_inserted_record},
    }
    return res


async def put_caregivers_child_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCaregiversChildId,
):
    child_id: Union[int, float] = raw_data.child_id
    user_id: Union[int, float] = raw_data.user_id

    query = db.query(models.Caregivers)
    query = query.filter(and_(models.Caregivers.child_id == child_id))
    caregivers_edited_record = query.first()

    if caregivers_edited_record:
        for key, value in {"user_id": user_id, "child_id": child_id}.items():
            setattr(caregivers_edited_record, key, value)

        db.commit()

        db.refresh(caregivers_edited_record)

        caregivers_edited_record = (
            caregivers_edited_record.to_dict()
            if hasattr(caregivers_edited_record, "to_dict")
            else vars(caregivers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"caregivers_edited_record": caregivers_edited_record},
    }
    return res


async def put_children_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutChildrenId,
):
    id: Union[int, float] = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    name: str = raw_data.name
    mascot_type: str = raw_data.mascot_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Children)
    query = query.filter(and_(models.Children.id == id))
    children_edited_record = query.first()

    if children_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "mascot_type": mascot_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(children_edited_record, key, value)

        db.commit()

        db.refresh(children_edited_record)

        children_edited_record = (
            children_edited_record.to_dict()
            if hasattr(children_edited_record, "to_dict")
            else vars(children_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"children_edited_record": children_edited_record},
    }
    return res


async def delete_children_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Children)
    query = query.filter(and_(models.Children.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        children_deleted = record_to_delete.to_dict()
    else:
        children_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"children_deleted": children_deleted},
    }
    return res


async def delete_caregivers_child_id(
    request: Request, db: Session, child_id: Union[int, float]
):

    query = db.query(models.Caregivers)
    query = query.filter(and_(models.Caregivers.child_id == child_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        caregivers_deleted = record_to_delete.to_dict()
    else:
        caregivers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"caregivers_deleted": caregivers_deleted},
    }
    return res


async def get_potty_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PottySessions)
    query = query.filter(and_(models.PottySessions.id == id))

    potty_sessions_one = query.first()

    potty_sessions_one = (
        (
            potty_sessions_one.to_dict()
            if hasattr(potty_sessions_one, "to_dict")
            else vars(potty_sessions_one)
        )
        if potty_sessions_one
        else potty_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"potty_sessions_one": potty_sessions_one},
    }
    return res


async def post_potty_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostPottySessions,
):
    child_id: Union[int, float] = raw_data.child_id
    user_id: Union[int, float] = raw_data.user_id
    outcome: str = raw_data.outcome
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "outcome": outcome,
        "user_id": user_id,
        "child_id": child_id,
        "created_at_dt": created_at_dt,
    }
    new_potty_sessions = models.PottySessions(**record_to_be_added)
    db.add(new_potty_sessions)
    db.commit()
    db.refresh(new_potty_sessions)
    potty_sessions_inserted_record = new_potty_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"potty_sessions_inserted_record": potty_sessions_inserted_record},
    }
    return res


async def put_potty_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPottySessionsId,
):
    id: Union[int, float] = raw_data.id
    child_id: Union[int, float] = raw_data.child_id
    user_id: Union[int, float] = raw_data.user_id
    outcome: str = raw_data.outcome
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PottySessions)
    query = query.filter(and_(models.PottySessions.id == id))
    potty_sessions_edited_record = query.first()

    if potty_sessions_edited_record:
        for key, value in {
            "id": id,
            "outcome": outcome,
            "user_id": user_id,
            "child_id": child_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(potty_sessions_edited_record, key, value)

        db.commit()

        db.refresh(potty_sessions_edited_record)

        potty_sessions_edited_record = (
            potty_sessions_edited_record.to_dict()
            if hasattr(potty_sessions_edited_record, "to_dict")
            else vars(potty_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"potty_sessions_edited_record": potty_sessions_edited_record},
    }
    return res


async def delete_potty_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.PottySessions)
    query = query.filter(and_(models.PottySessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        potty_sessions_deleted = record_to_delete.to_dict()
    else:
        potty_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"potty_sessions_deleted": potty_sessions_deleted},
    }
    return res


async def post_rewards(
    request: Request,
    db: Session,
    raw_data: schemas.PostRewards,
):
    child_id: Union[int, float] = raw_data.child_id
    reward_type: str = raw_data.reward_type
    chart_slot: Union[int, float] = raw_data.chart_slot
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "child_id": child_id,
        "chart_slot": chart_slot,
        "reward_type": reward_type,
        "created_at_dt": created_at_dt,
    }
    new_rewards = models.Rewards(**record_to_be_added)
    db.add(new_rewards)
    db.commit()
    db.refresh(new_rewards)
    rewards_inserted_record = new_rewards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_inserted_record": rewards_inserted_record},
    }
    return res


async def put_rewards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRewardsId,
):
    id: Union[int, float] = raw_data.id
    child_id: Union[int, float] = raw_data.child_id
    reward_type: str = raw_data.reward_type
    chart_slot: Union[int, float] = raw_data.chart_slot
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))
    rewards_edited_record = query.first()

    if rewards_edited_record:
        for key, value in {
            "id": id,
            "child_id": child_id,
            "chart_slot": chart_slot,
            "reward_type": reward_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(rewards_edited_record, key, value)

        db.commit()

        db.refresh(rewards_edited_record)

        rewards_edited_record = (
            rewards_edited_record.to_dict()
            if hasattr(rewards_edited_record, "to_dict")
            else vars(rewards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_edited_record": rewards_edited_record},
    }
    return res


async def delete_rewards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Rewards)
    query = query.filter(and_(models.Rewards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rewards_deleted = record_to_delete.to_dict()
    else:
        rewards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rewards_deleted": rewards_deleted},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJ0cnlfbmV3X21vZGVsQHlvcG1haWwuY29tIiwgInVzZXJfaWQiOiAiNTVmNWZjZmYyYWNjNDczNDkzNDQyZTU4Y2ViMTUxNmIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiNTVmNWZjZmYyYWNjNDczNDkzNDQyZTU4Y2ViMTUxNmIiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzU2NTM1NDAsICJleHBpcnlfdGltZSI6IDE3NzU2NTM1NDB9MYNeDOB3rei0AEnmlaFU4LE2vQ-qvCjCV8rR05KrpNP42XVmJXmn87_BCGVmX4DA1Be-qb5ZTDg-YkAp-OgVBw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_d07f2e75f48a47eabee1b8fc0de006ae",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """dV_hr5erMWWItYqJBjOxBHOlWi4xW2sfa9-FAPS2Y38="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """dV_hr5erMWWItYqJBjOxBHOlWi4xW2sfa9-FAPS2Y38=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": user_profile},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """dV_hr5erMWWItYqJBjOxBHOlWi4xW2sfa9-FAPS2Y38="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 43200),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
