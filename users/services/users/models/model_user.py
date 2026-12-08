from typing import Literal

from pydantic import BaseModel, Field


class UserData(BaseModel):
    email: str
    name: str


class RegisterResponse(BaseModel):
    success: Literal[True]
    user: UserData
    access_token: str = Field(alias='accessToken')
    refresh_token: str = Field(alias='refreshToken')


class LoginResponse(BaseModel):
    success: Literal[True]
    user: UserData
    access_token: str = Field(alias='accessToken')
    refresh_token: str = Field(alias='refreshToken')


class DeleteUserResponse(BaseModel):
    success: Literal[True]
    message: str


class ErrorResponse(BaseModel):
    success: Literal[False]
    message: str
