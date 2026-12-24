
from utils.authentication import (
    hash_password,
    verify_password,
    authenticate_user
)


print("AUTHENTICATION TEST")
print("=" * 40)

# Test password hashing
password = "TestPassword123!"

hashed = hash_password(password)

print("Password hashing:", "PASSED")

# Test correct password
assert verify_password(password, hashed)

print("Correct password verification: PASSED")

# Test incorrect password
assert not verify_password("WrongPassword", hashed)

print("Incorrect password rejection: PASSED")

# Test invalid credentials
assert not authenticate_user(
    "wrong_user",
    "wrong_password"
)

print("Invalid login rejection: PASSED")

print("\nALL AUTHENTICATION TESTS PASSED")
