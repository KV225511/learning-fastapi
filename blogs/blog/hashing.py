from passlib.context import CryptContext

pwd_cxt=CryptContext(schemes=["bcrypt"],deprecated="auto")

class Hash():
    def bcrypt(password):
        return pwd_cxt.hash(password)
    
    def verify(userpass,reqpass):
        return pwd_cxt.verify(reqpass,userpass)