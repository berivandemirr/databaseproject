from flask import Flask, render_template, request, redirect
from sqlalchemy import or_
from models import db, Thesis, Author, University, Language, Institute

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/GTS_DB"
    "?driver=ODBC+Driver+17+for+SQL+Server"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():
    return "Flask çalışıyor"


@app.route("/thesis")
def thesis_list():
    theses = Thesis.query.order_by(Thesis.T_YEAR.desc()).all()

    authors = {a.AUTHOR_ID: a.AUTHOR_NAME for a in Author.query.all()}
    unis = {u.UNI_ID: u.UNI_NAME for u in University.query.all()}
    langs = {l.LANG_ID: l.LANG_TYPE for l in Language.query.all()}

    return render_template(
        "thesis_list.html",
        theses=theses,
        authors=authors,
        unis=unis,
        langs=langs
    )


@app.route("/thesis/<int:t_no>")
def thesis_detail(t_no):
    t = Thesis.query.get_or_404(t_no)

    author = Author.query.get(t.AUTHOR_ID)
    uni = University.query.get(t.UNI_ID)
    lang = Language.query.get(t.LANG_ID)

    return render_template(
        "thesis_detail.html",
        t=t,
        author=author,
        uni=uni,
        lang=lang
    )


@app.route("/search")
def search():
    year = (request.args.get("year") or "").strip()
    uni_id = (request.args.get("uni_id") or "").strip()
    lang_id = (request.args.get("lang_id") or "").strip()
    q = (request.args.get("q") or "").strip()

    query = Thesis.query

    if year.isdigit():
        query = query.filter(Thesis.T_YEAR == int(year))

    if uni_id.isdigit():
        query = query.filter(Thesis.UNI_ID == int(uni_id))

    if lang_id.isdigit():
        query = query.filter(Thesis.LANG_ID == int(lang_id))

    if q:
        like = f"%{q}%"
        query = query.filter(
            or_(
                Thesis.T_TITLE.like(like),
                Thesis.T_ABSTRACT.like(like)
            )
        )

    results = query.order_by(Thesis.T_YEAR.desc()).all()

    authors = {a.AUTHOR_ID: a.AUTHOR_NAME for a in Author.query.all()}
    unis = University.query.order_by(University.UNI_NAME.asc()).all()
    langs = Language.query.order_by(Language.LANG_TYPE.asc()).all()

    return render_template(
        "search.html",
        results=results,
        authors=authors,
        unis=unis,
        langs=langs,
        year=year,
        uni_id=uni_id,
        lang_id=lang_id,
        q=q
    )
@app.route("/add", methods=["GET", "POST"])
def add_thesis():
    if request.method == "POST":
        thesis = Thesis(
            T_NO=int(request.form["T_NO"]),
            T_TITLE=request.form["T_TITLE"],
            T_ABSTRACT=request.form["T_ABSTRACT"],
            T_YEAR=int(request.form["T_YEAR"]),
            T_SUBDATE=request.form["T_SUBDATE"],
            T_INS=int(request.form["T_INS"]),
            T_TYPE=request.form["T_TYPE"],
            T_PAGE=int(request.form["T_PAGE"]),
            AUTHOR_ID=int(request.form["AUTHOR_ID"]),
            UNI_ID=int(request.form["UNI_ID"]),
            TOPIC_ID=1,  
            LANG_ID=int(request.form["LANG_ID"])
        )
        db.session.add(thesis)
        db.session.commit()
        return redirect("/thesis")

    
    authors = Author.query.all()
    unis = University.query.all()
    langs = Language.query.all()
    institutes = Institute.query.all()

    return render_template(
        "add_thesis.html",
        authors=authors,
        unis=unis,
        langs=langs,
        institutes=institutes
    )


if __name__ == "__main__":
    app.run(debug=True)
