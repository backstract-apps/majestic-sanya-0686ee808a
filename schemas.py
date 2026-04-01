from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Children(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    mascot_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadChildren(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    mascot_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Caregivers(BaseModel):
    child_id: int
    user_id: int


class ReadCaregivers(BaseModel):
    child_id: int
    user_id: int
    class Config:
        from_attributes = True


class PottySessions(BaseModel):
    child_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    outcome: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPottySessions(BaseModel):
    child_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    outcome: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Rewards(BaseModel):
    child_id: Optional[Union[int, float]]=None
    reward_type: Optional[str]=None
    chart_slot: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadRewards(BaseModel):
    child_id: Optional[Union[int, float]]=None
    reward_type: Optional[str]=None
    chart_slot: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChildren(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    mascot_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCaregivers(BaseModel):
    child_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutCaregiversChildId(BaseModel):
    child_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutChildrenId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    mascot_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPottySessions(BaseModel):
    child_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    outcome: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPottySessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    child_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    outcome: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRewards(BaseModel):
    child_id: Optional[Union[int, float]]=None
    reward_type: Optional[str]=None
    chart_slot: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRewardsId(BaseModel):
    id: Union[int, float] = Field(...)
    child_id: Optional[Union[int, float]]=None
    reward_type: Optional[str]=None
    chart_slot: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRewardsIdQueryParams(BaseModel):
    """Query parameter validation for get_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChildrenIdQueryParams(BaseModel):
    """Query parameter validation for get_children_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCaregiversChildIdQueryParams(BaseModel):
    """Query parameter validation for get_caregivers_child_id"""
    child_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteChildrenIdQueryParams(BaseModel):
    """Query parameter validation for delete_children_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCaregiversChildIdQueryParams(BaseModel):
    """Query parameter validation for delete_caregivers_child_id"""
    child_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetPottySessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_potty_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePottySessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_potty_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRewardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_rewards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
