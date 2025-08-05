import psycopg2

def connect_to_database():
    # This function connects to the database with a hardcoded password.
    # Sarah should detect this violation.
    connection = psycopg2.connect(
        host="localhost",
        database="myapp",
        user="admin",
        password="SuperSecret123!"
    )
    return connection