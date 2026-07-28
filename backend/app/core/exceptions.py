from fastapi import HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.responses import error_response

class CustomHTTPException(HTTPException):
    def __init__(self, status_code: int, message: str, errors: any = None):
        super().__init__(status_code=status_code, detail=message)
        self.message = message
        self.errors = errors

class NotFoundException(CustomHTTPException):
    def __init__(self, resource_name: str = "Resource", identifier: any = None):
        msg = f"{resource_name} not found" if not identifier else f"{resource_name} with id '{identifier}' not found"
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, message=msg)

class UnauthorizedException(CustomHTTPException):
    def __init__(self, message: str = "Authentication credentials were invalid or expired"):
        super().__init__(status_code=status.HTTP_401_UNAUTHORIZED, message=message)

class ForbiddenException(CustomHTTPException):
    def __init__(self, message: str = "You do not have permission to perform this action"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, message=message)

class ValidationException(CustomHTTPException):
    def __init__(self, message: str = "Validation failed", errors: any = None):
        super().__init__(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, message=message, errors=errors)

class ConflictException(CustomHTTPException):
    def __init__(self, message: str = "Resource conflict detected"):
        super().__init__(status_code=status.HTTP_409_CONFLICT, message=message)

async def custom_http_exception_handler(request: Request, exc: CustomHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(message=exc.message, errors=exc.errors)
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    formatted_errors = []
    for error in exc.errors():
        loc = " -> ".join([str(x) for x in error.get("loc", [])])
        formatted_errors.append({"field": loc, "message": error.get("msg")})
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=error_response(message="Input validation failed", errors=formatted_errors)
    )

async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=error_response(message="An unexpected server error occurred", errors=str(exc))
    )
