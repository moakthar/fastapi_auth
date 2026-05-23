from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):

    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):

    username: str
    password: str

class ForgotPassword(BaseModel):

    email: EmailStr

class ResetPassword(BaseModel):

    reset_token: str

    password: str