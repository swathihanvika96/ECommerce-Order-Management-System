from fastapi import Depends, HTTPException, status

from app.utils.dependencies import get_current_user


def get_current_admin(
    current_user=Depends(get_current_user)
):

    if current_user.role != "Admin":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user


def get_current_customer(
    current_user=Depends(get_current_user)
):

    if current_user.role != "Customer":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Customer access required"
        )

    return current_user