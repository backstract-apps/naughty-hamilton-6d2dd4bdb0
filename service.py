from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def get_titles(request: Request, db: Session):

    query = db.query(models.Titles)

    titles_all = query.all()
    titles_all = (
        [new_data.to_dict() for new_data in titles_all] if titles_all else titles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"titles_all": titles_all},
    }
    return res


async def get_episodes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Episodes)
    query = query.filter(and_(models.Episodes.id == id))

    episodes_one = query.first()

    episodes_one = (
        (
            episodes_one.to_dict()
            if hasattr(episodes_one, "to_dict")
            else vars(episodes_one)
        )
        if episodes_one
        else episodes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"episodes_one": episodes_one},
    }
    return res


async def post_episodes(
    request: Request,
    db: Session,
    raw_data: schemas.PostEpisodes,
):
    title_id: Union[int, float] = raw_data.title_id
    season_number: Union[int, float] = raw_data.season_number
    episode_number: Union[int, float] = raw_data.episode_number
    name: str = raw_data.name
    video_url: str = raw_data.video_url

    record_to_be_added = {
        "name": name,
        "title_id": title_id,
        "video_url": video_url,
        "season_number": season_number,
        "episode_number": episode_number,
    }
    new_episodes = models.Episodes(**record_to_be_added)
    db.add(new_episodes)
    db.commit()
    # db.refresh(new_episodes)
    episodes_inserted_record = new_episodes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"episodes_inserted_record": episodes_inserted_record},
    }
    return res


async def put_episodes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEpisodesId,
):
    id: Union[int, float] = raw_data.id
    title_id: Union[int, float] = raw_data.title_id
    season_number: Union[int, float] = raw_data.season_number
    episode_number: Union[int, float] = raw_data.episode_number
    name: str = raw_data.name
    video_url: str = raw_data.video_url

    query = db.query(models.Episodes)
    query = query.filter(and_(models.Episodes.id == id))
    episodes_edited_record = query.first()

    if episodes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "title_id": title_id,
            "video_url": video_url,
            "season_number": season_number,
            "episode_number": episode_number,
        }.items():
            setattr(episodes_edited_record, key, value)

        db.commit()

        # db.refresh(episodes_edited_record)

        episodes_edited_record = (
            episodes_edited_record.to_dict()
            if hasattr(episodes_edited_record, "to_dict")
            else vars(episodes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"episodes_edited_record": episodes_edited_record},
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


async def post_favorites(
    request: Request,
    db: Session,
    raw_data: schemas.PostFavorites,
):
    user_id: Union[int, float] = raw_data.user_id
    title_id: Union[int, float] = raw_data.title_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "title_id": title_id,
        "created_at_dt": created_at_dt,
    }
    new_favorites = models.Favorites(**record_to_be_added)
    db.add(new_favorites)
    db.commit()
    # db.refresh(new_favorites)
    favorites_inserted_record = new_favorites.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_inserted_record": favorites_inserted_record},
    }
    return res


async def delete_favorites_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        favorites_deleted = record_to_delete.to_dict()
    else:
        favorites_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_deleted": favorites_deleted},
    }
    return res


async def post_watch_progress(
    request: Request,
    db: Session,
    raw_data: schemas.PostWatchProgress,
):
    user_id: Union[int, float] = raw_data.user_id
    episode_id: Union[int, float] = raw_data.episode_id
    progress_seconds: Union[int, float] = raw_data.progress_seconds
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "episode_id": episode_id,
        "created_at_dt": created_at_dt,
        "progress_seconds": progress_seconds,
    }
    new_watch_progress = models.WatchProgress(**record_to_be_added)
    db.add(new_watch_progress)
    db.commit()
    # db.refresh(new_watch_progress)
    watch_progress_inserted_record = new_watch_progress.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_progress_inserted_record": watch_progress_inserted_record},
    }
    return res


async def delete_watch_progress_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.WatchProgress)
    query = query.filter(and_(models.WatchProgress.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        watch_progress_deleted = record_to_delete.to_dict()
    else:
        watch_progress_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_progress_deleted": watch_progress_deleted},
    }
    return res


async def post_titles(
    request: Request,
    db: Session,
    raw_data: schemas.PostTitles,
):
    name: str = raw_data.name
    type: str = raw_data.type
    genres: str = raw_data.genres
    rating: float = raw_data.rating
    poster_url: str = raw_data.poster_url

    record_to_be_added = {
        "name": name,
        "type": type,
        "genres": genres,
        "rating": rating,
        "poster_url": poster_url,
    }
    new_titles = models.Titles(**record_to_be_added)
    db.add(new_titles)
    db.commit()
    # db.refresh(new_titles)
    titles_inserted_record = new_titles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"titles_inserted_record": titles_inserted_record},
    }
    return res


async def delete_titles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Titles)
    query = query.filter(and_(models.Titles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        titles_deleted = record_to_delete.to_dict()
    else:
        titles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"titles_deleted": titles_deleted},
    }
    return res


async def get_favorites(request: Request, db: Session):

    query = db.query(models.Favorites)

    favorites_all = query.all()
    favorites_all = (
        [new_data.to_dict() for new_data in favorites_all]
        if favorites_all
        else favorites_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_all": favorites_all},
    }
    return res


async def get_episodes(request: Request, db: Session):

    query = db.query(models.Episodes)

    episodes_all = query.all()
    episodes_all = (
        [new_data.to_dict() for new_data in episodes_all]
        if episodes_all
        else episodes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"episodes_all": episodes_all},
    }
    return res


async def get_favorites_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))

    favorites_one = query.first()

    favorites_one = (
        (
            favorites_one.to_dict()
            if hasattr(favorites_one, "to_dict")
            else vars(favorites_one)
        )
        if favorites_one
        else favorites_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_one": favorites_one},
    }
    return res


async def get_watch_progress_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WatchProgress)
    query = query.filter(and_(models.WatchProgress.id == id))

    watch_progress_one = query.first()

    watch_progress_one = (
        (
            watch_progress_one.to_dict()
            if hasattr(watch_progress_one, "to_dict")
            else vars(watch_progress_one)
        )
        if watch_progress_one
        else watch_progress_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_progress_one": watch_progress_one},
    }
    return res


async def get_watch_progress(request: Request, db: Session):

    query = db.query(models.WatchProgress)

    watch_progress_all = query.all()
    watch_progress_all = (
        [new_data.to_dict() for new_data in watch_progress_all]
        if watch_progress_all
        else watch_progress_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_progress_all": watch_progress_all},
    }
    return res


async def get_titles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Titles)
    query = query.filter(and_(models.Titles.id == id))

    titles_one = query.first()

    titles_one = (
        (titles_one.to_dict() if hasattr(titles_one, "to_dict") else vars(titles_one))
        if titles_one
        else titles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"titles_one": titles_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_watch_progress_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWatchProgressId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    episode_id: Union[int, float] = raw_data.episode_id
    progress_seconds: Union[int, float] = raw_data.progress_seconds
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.WatchProgress)
    query = query.filter(and_(models.WatchProgress.id == id))
    watch_progress_edited_record = query.first()

    if watch_progress_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "episode_id": episode_id,
            "created_at_dt": created_at_dt,
            "progress_seconds": progress_seconds,
        }.items():
            setattr(watch_progress_edited_record, key, value)

        db.commit()

        # db.refresh(watch_progress_edited_record)

        watch_progress_edited_record = (
            watch_progress_edited_record.to_dict()
            if hasattr(watch_progress_edited_record, "to_dict")
            else vars(watch_progress_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watch_progress_edited_record": watch_progress_edited_record},
    }
    return res


async def put_favorites_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFavoritesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title_id: Union[int, float] = raw_data.title_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Favorites)
    query = query.filter(and_(models.Favorites.id == id))
    favorites_edited_record = query.first()

    if favorites_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "title_id": title_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(favorites_edited_record, key, value)

        db.commit()

        # db.refresh(favorites_edited_record)

        favorites_edited_record = (
            favorites_edited_record.to_dict()
            if hasattr(favorites_edited_record, "to_dict")
            else vars(favorites_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"favorites_edited_record": favorites_edited_record},
    }
    return res


async def put_titles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTitlesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    type: str = raw_data.type
    genres: str = raw_data.genres
    rating: float = raw_data.rating
    poster_url: str = raw_data.poster_url

    query = db.query(models.Titles)
    query = query.filter(and_(models.Titles.id == id))
    titles_edited_record = query.first()

    if titles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "type": type,
            "genres": genres,
            "rating": rating,
            "poster_url": poster_url,
        }.items():
            setattr(titles_edited_record, key, value)

        db.commit()

        # db.refresh(titles_edited_record)

        titles_edited_record = (
            titles_edited_record.to_dict()
            if hasattr(titles_edited_record, "to_dict")
            else vars(titles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"titles_edited_record": titles_edited_record},
    }
    return res


async def delete_episodes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Episodes)
    query = query.filter(and_(models.Episodes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        episodes_deleted = record_to_delete.to_dict()
    else:
        episodes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"episodes_deleted": episodes_deleted},
    }
    return res
