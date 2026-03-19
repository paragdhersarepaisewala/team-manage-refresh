import uuid
from typing import Any, Optional

# Basic regex for email validation.
# This pattern is robust enough for most common email formats but can be expanded if needed.
EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

def is_valid_uuid(uuid_str: str) -> bool:
    """
    Checks if a string is a valid UUID (version 4 is commonly used for new IDs).

    Args:
        uuid_str: The string to validate.

    Returns:
        True if the string is a valid UUID4, False otherwise.
    """
    try:
        val = uuid.UUID(uuid_str, version=4)
        # Ensure the string representation matches the original to prevent partial matches
        return str(val) == uuid_str
    except ValueError:
        return False

def is_valid_email(email: str) -> bool:
    """
    Checks if a string is a valid email address using a predefined regex pattern.

    Args:
        email: The string to validate as an email.

    Returns:
        True if the string matches the email pattern, False otherwise.
    """
    if not isinstance(email, str):
        return False
    return bool(EMAIL_REGEX.fullmatch(email))

def sanitize_string(input_str: Optional[str], max_length: Optional[int] = None) -> str:
    """
    Sanitizes a string by stripping leading/trailing whitespace and optionally
    truncating it to a maximum length. Returns an empty string if the input is None.

    Args:
        input_str: The string to sanitize.
        max_length: Optional maximum length for the string. If None, no truncation occurs.

    Returns:
        The sanitized string.
    """
    if input_str is None:
        return ""
    sanitized = input_str.strip()
    if max_length is not None and len(sanitized) > max_length:
        return sanitized[:max_length]
    return sanitized

def is_valid_jwt_token_format(token: str) -> bool:
    """
    Performs a basic structural check to determine if a string *looks like* a JWT.
    It verifies if the token consists of three parts separated by dots, and that
    each part appears to contain valid base64url characters.
    This function does NOT validate the token's signature, expiry, or content;
    it only checks for a well-formed JWT structure.

    Args:
        token: The string to check.

    Returns:
        True if the string has a valid JWT structure, False otherwise.
    """
    if not isinstance(token, str):
        return False
    parts = token.split('.')
    # A JWT typically has three parts: header, payload, signature
    if len(parts) != 3:
        return False
    # Check that each part is non-empty and contains valid base64url characters
    # (alphanumeric, -, _). This is a structural check, not a full base64url decode.
    for part in parts:
        if not part:
            return False
        if not re.fullmatch(r"^[a-zA-Z0-9\-_]+$", part):
            return False
    return True

def is_valid_positive_integer(value: Any) -> bool:
    """
    Checks if a value is a positive integer (greater than 0).

    Args:
        value: The value to check.

    Returns:
        True if the value is a positive integer, False otherwise.
    """
    return isinstance(value, int) and value > 0

def is_valid_non_negative_integer(value: Any) -> bool:
    """
    Checks if a value is a non-negative integer (greater than or equal to 0).

    Args:
        value: The value to check.

    Returns:
        True if the value is a non-negative integer, False otherwise.
    """
    return isinstance(value, int) and value >= 0