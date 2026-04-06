from typing import Optional

from fastapi import Header


async def get_request_user_id(x_user_id: Optional[str] = Header(default=None)) -> Optional[str]:
    return x_user_id
