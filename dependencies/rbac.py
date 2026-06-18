from fastapi import Depends, HTTPException
from dependencies.current_user import current_user

def require_role(allowed_roles: list):
    def role_checker(current_user=Depends(current_user)):
        role_name = current_user.role

        if role_name not in allowed_roles:
            raise HTTPException(status_code=403, detail="Access Denied")
        return current_user
    return role_checker