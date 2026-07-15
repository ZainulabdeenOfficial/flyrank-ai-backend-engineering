from fastapi import APIRouter, Depends, HTTPException, Request, status

from .auth import UserStore, create_access_token
from .dependencies import get_current_user
from .models import Token, UserCreate, UserLogin, UserResponse

router = APIRouter(prefix="/auth", tags=["auth"])


async def _get_store(request: Request) -> UserStore:
    return request.app.state.store


@router.post("/register", response_model=UserResponse, status_code=201)
async def register(data: UserCreate, store: UserStore = Depends(_get_store)):
    try:
        user = await store.register(data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    return UserResponse(id=user.id, email=user.email)


@router.post("/login", response_model=Token)
async def login(data: UserLogin, store: UserStore = Depends(_get_store)):
    user = await store.authenticate(data.email, data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )
    token = create_access_token(str(user.email))
    return Token(access_token=token)


@router.get("/me", response_model=UserResponse)
async def me(email: str = Depends(get_current_user), store: UserStore = Depends(_get_store)):
    user = await store.get_by_email(email)
    return UserResponse(id=user.id, email=user.email)
