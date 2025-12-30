from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Thesis(db.Model):
    __tablename__ = "THESIS"
    T_NO = db.Column(db.Integer, primary_key=True, autoincrement=False)
    T_TITLE = db.Column(db.String(500), nullable=False)
    T_ABSTRACT = db.Column(db.String(5000), nullable=False)
    T_YEAR = db.Column(db.Integer, nullable=False)
    T_SUBDATE = db.Column(db.DateTime, nullable=False)
    T_INS = db.Column(db.Integer, nullable=False)
    T_TYPE = db.Column(db.String(50), nullable=False)
    T_PAGE = db.Column(db.Integer, nullable=False)
    AUTHOR_ID = db.Column(db.Integer, nullable=False)
    UNI_ID = db.Column(db.Integer, nullable=False)
    TOPIC_ID = db.Column(db.Integer, nullable=False)
    LANG_ID = db.Column(db.Integer, nullable=False)


class Author(db.Model):
    __tablename__ = "AUTHOR"
    AUTHOR_ID = db.Column(db.Integer, primary_key=True)
    AUTHOR_NAME = db.Column(db.String(100), nullable=False)


class University(db.Model):
    __tablename__ = "UNIVERSITY"
    UNI_ID = db.Column(db.Integer, primary_key=True)
    UNI_NAME = db.Column(db.String(200), nullable=False)


class Language(db.Model):
    __tablename__ = "LANGUAGE"
    LANG_ID = db.Column(db.Integer, primary_key=True)
    LANG_TYPE = db.Column(db.String(50), nullable=False)

class Institute(db.Model):
    __tablename__ = "INSTITUTE"
    INS_ID = db.Column(db.Integer, primary_key=True)
    UNI_ID = db.Column(db.Integer, nullable=False)
    INS_NAME = db.Column(db.String(200), nullable=False)

