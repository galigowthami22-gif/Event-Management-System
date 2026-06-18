from fastapi.responses import JSONResponse

class EventNotFoundException(Exception):
    pass

class RegistrationException(Exception):
    pass