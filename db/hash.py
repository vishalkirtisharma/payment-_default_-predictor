from passlib.context import CryptContext

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

class Hash:
    @staticmethod
    def bcrypt(password: str) -> str:
        return pwd_context.hash(password)
    
    @staticmethod
    def verify_password(hashed_password: str, plain_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)



# Demo for testing
if __name__ == "__main__":
    password = "mysecretpassword"
    
    # Hash the password
    hashed = Hash.bcrypt(password)
    print(f"Plain password: {password}")
    print(f"Hashed password: {hashed}")
    
    # Verify correct password
    is_valid = Hash.verify_password(hashed, password)
    print(f"Verification with correct password: {is_valid}")
    
    # Verify wrong password
    is_valid_wrong = Hash.verify_password(hashed, "wrongpassword")
    print(f"Verification with wrong password: {is_valid_wrong}")