import pymysql
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME


def getconnection():
    return pymysql.connect(
        host=DB_HOST,
        user=DB_USER,
        passwd=DB_PASSWORD,
        db=DB_NAME
    )


def verifymobile(mobile):
    if mobile.isdigit() and len(mobile) == 10 and mobile[0] in "6789":
        return True
    return False


def verifyemail(email):
    if email.count("@") == 1 and 1 <= email.count(".") <= 2 and len(email) >= 5:
        return True
    return False
