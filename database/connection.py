from mongoengine import connect
from config.setting import MONGODB_DB , MONGODB_URL

def connect_database():
    connect(db=MONGODB_DB,host=MONGODB_URL)