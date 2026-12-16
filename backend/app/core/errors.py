class DomainError(Exception):
    """Base class for all expected business errors."""

    status = 500
    code = "DOMAIN_ERROR"
    default_message = "Something went wrong."

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message
        super().__init__(self.message)


class ResourceNotFoundError(DomainError):
    status = 404
    code = "NOT_FOUND"
    default_message = "Resource not found."


class ResourceAlreadyExistsError(DomainError):
    status = 409
    code = "ALREADY_EXISTS"
    default_message = "Resource already exists."


class BusinessRuleViolationError(DomainError):
    code = 422
    code = "BUSINESS_RULE_VIOLATION"
    default_message = "This action isn't allowed."


class RequesetValidationError(DomainError):
    code = 422
    code = "REQUEST_VALIDATION_ERROR"
    default_message = "This action isn't allowed."


class UnauthorizedError(DomainError):
    status = 401
    code = "PERMISSION_DENIED"
    default_message = "You don't have permission to do this."


class ForbiddenError(DomainError):
    status = 403
    code = "PERMISSION_DENIED"
    default_message = "You don't have permission to do this."
