class LibraryException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class ResourceNotFoundException(LibraryException):
    def __init__(self, resource: str, identifier: any):
        message = f"{resource} with id {identifier} not found"
        super().__init__(message, status_code=404)

class ResourceAlreadyExistsException(LibraryException):
    def __init__(self, resource: str, field: str, value: any):
        message = f"{resource} with {field}='{value}' already exists"
        super().__init__(message, status_code=409)

class ValidationException(LibraryException):
    def __init__(self, message: str):
        super().__init__(message, status_code=422)

class BusinessRuleViolationException(LibraryException):
    def __init__(self, message: str):
        super().__init__(message, status_code=400)
