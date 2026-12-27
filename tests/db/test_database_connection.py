import pytest


@pytest.mark.db
def test_sql_server_connection_and_query(sql_connection):
    """Basic DB connectivity check; uses a read-only SELECT."""
    cursor = sql_connection.cursor()
    cursor.execute("SELECT 1 AS health_check")
    row = cursor.fetchone()
    assert row[0] == 1
    cursor.close()
