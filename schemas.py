from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Titles(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    genres: Optional[str]=None
    rating: Optional[float]=None
    poster_url: Optional[str]=None


class ReadTitles(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    genres: Optional[str]=None
    rating: Optional[float]=None
    poster_url: Optional[str]=None
    class Config:
        from_attributes = True


class Episodes(BaseModel):
    title_id: Optional[Union[int, float]]=None
    season_number: Optional[Union[int, float]]=None
    episode_number: Optional[Union[int, float]]=None
    name: Optional[str]=None
    video_url: Optional[str]=None


class ReadEpisodes(BaseModel):
    title_id: Optional[Union[int, float]]=None
    season_number: Optional[Union[int, float]]=None
    episode_number: Optional[Union[int, float]]=None
    name: Optional[str]=None
    video_url: Optional[str]=None
    class Config:
        from_attributes = True


class WatchProgress(BaseModel):
    user_id: Optional[Union[int, float]]=None
    episode_id: Optional[Union[int, float]]=None
    progress_seconds: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWatchProgress(BaseModel):
    user_id: Optional[Union[int, float]]=None
    episode_id: Optional[Union[int, float]]=None
    progress_seconds: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Favorites(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadFavorites(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEpisodes(BaseModel):
    title_id: Optional[Union[int, float]]=None
    season_number: Optional[Union[int, float]]=None
    episode_number: Optional[Union[int, float]]=None
    name: Optional[str]=None
    video_url: Optional[str]=None

    class Config:
        from_attributes = True



class PutEpisodesId(BaseModel):
    id: Union[int, float] = Field(...)
    title_id: Optional[Union[int, float]]=None
    season_number: Optional[Union[int, float]]=None
    episode_number: Optional[Union[int, float]]=None
    name: Optional[str]=None
    video_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostFavorites(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWatchProgress(BaseModel):
    user_id: Optional[Union[int, float]]=None
    episode_id: Optional[Union[int, float]]=None
    progress_seconds: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTitles(BaseModel):
    name: Optional[str]=None
    type: Optional[str]=None
    genres: Optional[str]=None
    rating: Optional[Any]=None
    poster_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWatchProgressId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    episode_id: Optional[Union[int, float]]=None
    progress_seconds: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFavoritesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTitlesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    type: Optional[str]=None
    genres: Optional[str]=None
    rating: Optional[Any]=None
    poster_url: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEpisodesIdQueryParams(BaseModel):
    """Query parameter validation for get_episodes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFavoritesIdQueryParams(BaseModel):
    """Query parameter validation for delete_favorites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWatchProgressIdQueryParams(BaseModel):
    """Query parameter validation for delete_watch_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTitlesIdQueryParams(BaseModel):
    """Query parameter validation for delete_titles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFavoritesIdQueryParams(BaseModel):
    """Query parameter validation for get_favorites_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWatchProgressIdQueryParams(BaseModel):
    """Query parameter validation for get_watch_progress_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTitlesIdQueryParams(BaseModel):
    """Query parameter validation for get_titles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEpisodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_episodes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
