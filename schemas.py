from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CompletionStreaks(BaseModel):
    user_id: int
    streak_date: str
    tasks_completed: int
    created_at_dt: Optional[Any]=None


class ReadCompletionStreaks(BaseModel):
    user_id: int
    streak_date: str
    tasks_completed: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    user_id: int
    name: str
    color_tag: Optional[str]=None
    icon: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLists(BaseModel):
    user_id: int
    name: str
    color_tag: Optional[str]=None
    icon: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskReminders(BaseModel):
    task_id: int
    user_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None


class ReadTaskReminders(BaseModel):
    task_id: int
    user_id: int
    remind_at_dt: Any
    is_sent: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    due_time: Optional[str]=None
    is_completed: int
    completed_at_dt: Optional[Any]=None
    is_pinned_today: int
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    user_id: int
    list_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    due_time: Optional[str]=None
    is_completed: int
    completed_at_dt: Optional[Any]=None
    is_pinned_today: int
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserPreferences(BaseModel):
    user_id: int
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: int
    updated_at_dt: Optional[Any]=None


class ReadUserPreferences(BaseModel):
    user_id: int
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTaskReminders(BaseModel):
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskRemindersId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    remind_at_dt: str = Field(..., max_length=100)
    is_sent: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompletionStreaks(BaseModel):
    user_id: Union[int, float] = Field(...)
    streak_date: str = Field(..., max_length=100)
    tasks_completed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompletionStreaksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    streak_date: str = Field(..., max_length=100)
    tasks_completed: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color_tag: Optional[str]=None
    icon: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    color_tag: Optional[str]=None
    icon: Optional[str]=None
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    list_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    due_time: Optional[str]=None
    is_completed: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    is_pinned_today: Union[int, float] = Field(...)
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    list_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    due_time: Optional[str]=None
    is_completed: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    is_pinned_today: Union[int, float] = Field(...)
    sort_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserPreferences(BaseModel):
    user_id: Union[int, float] = Field(...)
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserPreferencesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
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

class GetTaskRemindersIdQueryParams(BaseModel):
    """Query parameter validation for get_task_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCompletionStreaksIdQueryParams(BaseModel):
    """Query parameter validation for get_completion_streaks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTaskRemindersIdQueryParams(BaseModel):
    """Query parameter validation for delete_task_reminders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompletionStreaksIdQueryParams(BaseModel):
    """Query parameter validation for delete_completion_streaks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserPreferencesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_preferences_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
