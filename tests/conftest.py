import os

# Tests use a separate database and never modify the live library database.
os.environ["LIBRARY_DB_PATH"] = f"/tmp/smart-library-test-{os.getuid()}.db"
