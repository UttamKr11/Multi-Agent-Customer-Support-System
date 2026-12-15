from app.config import settings
from app.db import init

init()

print("AWS access key configured:", bool(settings.aws_access_key_id))
print("AWS secret key configured:", bool(settings.aws_secret_access_key))