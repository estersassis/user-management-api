from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from uuid import UUID
from contextlib import asynccontextmanager

from src.database.orm import metadata, start_mappers
from src.database.session import engine, get_db, get_redis
from src.database.sqlalchemy_repository import UserRepository
from src.cache.redis_cache import RedisUserCache
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from src.domain.model import User
from src.domain.service import UserService


# Lifespan handler to create the database without needing to run migrations
@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        start_mappers()
    except Exception:
        pass

    metadata.create_all(bind=engine)

    yield


app = FastAPI(title="API de Gerenciamento de Usuários", lifespan=lifespan)


@app.exception_handler(UserNotFoundError)
async def user_not_found_handler(_request: Request, exc: UserNotFoundError):
    return JSONResponse(status_code=exc.code, content={"detail": exc.message})


@app.exception_handler(UserAlreadyExistsError)
async def user_already_exists_handler(_request: Request, exc: UserAlreadyExistsError):
    return JSONResponse(status_code=exc.code, content={"detail": exc.message})


def get_user_service(db: Session = Depends(get_db), cache_client=Depends(get_redis)):
    """
    Get the user service with the database and cache clients.
    """
    repo = UserRepository(db)
    cache = RedisUserCache(cache_client)
    return UserService(repo, cache)


@app.post("/usuarios", response_model=User, status_code=201)
def create_user(user: User, user_service: UserService = Depends(get_user_service)):
    return user_service.create_user(user)


@app.get("/usuarios/{user_id}", response_model=User)
def get_user(user_id: UUID, user_service: UserService = Depends(get_user_service)):
    return user_service.get_user(user_id)


@app.get("/usuarios", response_model=list[User])
def list_users(user_service: UserService = Depends(get_user_service)):
    return user_service.list_users()


@app.put("/usuarios/{user_id}", response_model=User)
def update_user(
    user: User, user_id: UUID, user_service: UserService = Depends(get_user_service)
):
    user.id = user_id
    return user_service.update_user(user)


@app.delete("/usuarios/{user_id}", status_code=200)
def delete_user(user_id: UUID, user_service: UserService = Depends(get_user_service)):
    user_service.delete_user(user_id)
    return None
