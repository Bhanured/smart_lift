import psycopg2


def connect_to_db(db_config):
    """
    Connect to Postgres and return connection
    :param db_config:
    :return:
    """
    try:
        conn = psycopg2.connect(**db_config)
        return conn
    except Exception as e:
        print("Error connecting to the database:", e)
        return None