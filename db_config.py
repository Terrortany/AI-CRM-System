"""Shared MySQL connection settings for the CRM prototype."""

import os

import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("CRM_DB_HOST", "localhost"),
        port=int(os.getenv("CRM_DB_PORT", "3306")),
        user=os.environ["CRM_DB_USER"],
        password=os.environ["CRM_DB_PASSWORD"],
        database=os.getenv("CRM_DB_NAME", "crm_db"),
    )
