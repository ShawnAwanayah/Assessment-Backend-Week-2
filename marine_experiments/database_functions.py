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
    query = """
    SELECT TO_CHAR(e.experiment_date, 'YYYY-MM-DD') AS experiment_date,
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
    ON (e.experiment_type_id = et.experiment_type_id)
    WHERE (%(exp_type)s::text IS NULL OR et.type_name = %(exp_type)s)
    AND (%(score_over)s::numeric IS NULL OR 100*e.score/et.max_score > %(score_over)s)
    ORDER BY experiment_date DESC;
        """
    # if exp_type is not None or score_over is not None:
    #     query += f" WHERE"
    #     if exp_type:
    #         query += f" et.type_name = '{exp_type}'"
    #     if exp_type and score_over:
    #         query += f" AND"
    #     if score_over:
    #         query += f" score > {score_over}"

    # query += ';'
    with conn.cursor() as cursor:
        cursor.execute(query, {'exp_type': exp_type, 'score_over': score_over})
        rows = cursor.fetchall()
    return rows


def delete_experiments_id(conn: connection, experiment_id: int) -> dict:
    """"""
    with conn.cursor() as cursor:

        query = """
        DELETE FROM experiment
        WHERE experiment_id = %(id)s
        RETURNING experiment_id, TO_CHAR(experiment_date, 'YYYY-MM-DD') AS experiment_date;
        """
        cursor.execute(query, {'id': experiment_id})
        deleted = cursor.fetchone()
        conn.commit()
        return deleted
