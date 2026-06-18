from pydantic import BaseModel, EmailStr

class RegisterSchema(BaseModel):
    username: str
    email: str
    password: str
    role: str = "Participant"

class LoginSchema(BaseModel):
    email: str
    password: str

class ChangePasswordSchema(BaseModel):
    old_password: str
    new_password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str

class ForgotPasswordSchema(BaseModel):
    email: EmailStr

class ResetPasswordSchema(BaseModel):
    email: str
    new_password: str