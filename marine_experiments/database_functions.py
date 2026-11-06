"""Functions that interact with the database."""

from psycopg2 import connect
from psycopg2.extras import RealDictCursor
from psycopg2.extensions import connection


def get_db_connection(dbname,
                      password="postgres") -> connection:
    """Returns a DB connection."""

    return connect(dbname=dbname,
                   host="localhost",
                   port=5432,
                   password=password,
                   cursor_factory=RealDictCursor)


def get_experiments(conn: connection, exp_type=None, score_over=None) -> dict:
    """Returns all the experiments"""
    with conn.cursor() as cursor:
        query = """
        SELECT e.experiment_date AS experiment_date,
        e.experiment_id AS experiment_id,
        et.type_name AS experiment_type,
        ROUND(100*e.score/et.max_score,2) AS score,
        sp.species_name AS species,
        sub.subject_id AS subject_id
        FROM experiment e 
        JOIN subject sub
        ON (e.subject_id = sub.subject_id)
        JOIN species sp
        ON (sub.species_id = sp.species_id)
        JOIN experiment_type et
        ON (e.experiment_type_id = et.experiment_type_id);
        """
        if exp_type is not None or score_over is not None:
            query += f" WHERE"
            if exp_type:
                query += f" et.type_name = '{exp_type}'"
            if exp_type and score_over:
                query += f" AND"
            if score_over:
                query += f" e.score > {score_over}"

        query += ';'
        cursor.execute(query)
        rows = cursor.fetchall()
        return rows


def delete_experiments_id(conn: connection, id: int) -> dict:
    """"""
    with conn.cursor() as cursor:

        query = """
        DELETE FROM experiment
        WHERE experiment_id = %(id)s
        """
        params = {"id": id}
        cursor.execute(query, params)
        conn.commit()
        return True
