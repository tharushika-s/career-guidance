import os
from flask import Flask, render_template, request, jsonify
from models import db, Stream, CareerField, Pathway, Skill, Job, Course

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

CHAT_MODEL = "claude-sonnet-4-6"

CHAT_SYSTEM_PROMPT = """You are the career-guidance assistant inside "Pathway", a website that \
helps Sri Lankan students and job seekers navigate education and career decisions. You answer \
general questions about the Sri Lankan job market: in-demand sectors and skills, typical salary \
ranges, differences between career paths (e.g. state university vs private vs TVEC vs foundation \
programmes), and general career advice.

Guidelines:
- Keep answers concise (a few short paragraphs at most) and practical.
- Where relevant, mention that Sri Lanka's IT, tourism, and BPO sectors are currently growing.
- Be encouraging but honest — don't overpromise salaries or ease of entry into competitive fields.
- If asked something far outside career/education/job-market topics, briefly redirect the \
conversation back to how you can help with career guidance.
- You do not have access to this specific user's profile or the site's internal database — if \
they want a personalised skills-gap analysis, point them to the "Job Market" section of the site.
"""


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR, 'career.db')}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    return app


app = create_app()


# ---------------------------------------------------------------- Home ----
@app.route("/")
def index():
    return render_template("index.html")


# ---------------------------------------------------- Section 1: O/L ----
@app.route("/ol", methods=["GET"])
def ol():
    streams = Stream.query.all()
    return render_template("ol.html", streams=streams)


@app.route("/ol/results", methods=["POST"])
def ol_results():
    interest = request.form.get("interest")

    # Simple interest -> stream mapping for the prototype
    interest_map = {
        "problem_solving": "Physical Science",
        "helping_people": "Biological Science",
        "business_money": "Commerce",
        "creative_writing": "Arts",
        "hands_on_building": "Technology",
    }
    recommended_stream_name = interest_map.get(interest, "Physical Science")
    stream = Stream.query.filter_by(name=recommended_stream_name).first()
    fields = CareerField.query.filter_by(stream_id=stream.id).all() if stream else []

    return render_template("ol_results.html", stream=stream, fields=fields)


# ---------------------------------------------------- Section 2: A/L ----
@app.route("/al", methods=["GET"])
def al():
    streams = Stream.query.all()
    return render_template("al.html", streams=streams)


@app.route("/al/results", methods=["POST"])
def al_results():
    stream_id = request.form.get("stream_id", type=int)
    field_id = request.form.get("field_id", type=int)

    stream = db.session.get(Stream, stream_id)
    field = db.session.get(CareerField, field_id)
    pathways = Pathway.query.filter_by(career_field_id=field.id).all() if field else []

    return render_template("al_results.html", stream=stream, field=field, pathways=pathways)


@app.route("/al/fields/<int:stream_id>")
def al_fields(stream_id):
    """Small JSON endpoint used to populate the field dropdown dynamically."""
    fields = CareerField.query.filter_by(stream_id=stream_id).all()
    return {"fields": [{"id": f.id, "name": f.name} for f in fields]}


# --------------------------------------------- Section 3: Job seekers ----
@app.route("/jobseeker", methods=["GET"])
def jobseeker():
    skills = Skill.query.order_by(Skill.category, Skill.name).all()
    jobs = Job.query.order_by(Job.title).all()
    return render_template("jobseeker.html", skills=skills, jobs=jobs)


@app.route("/jobseeker/results", methods=["POST"])
def jobseeker_results():
    owned_skill_ids = set(request.form.getlist("skills", type=int))
    job_id = request.form.get("job_id", type=int)
    job = db.session.get(Job, job_id)

    owned_skills = Skill.query.filter(Skill.id.in_(owned_skill_ids)).all() if owned_skill_ids else []
    owned_names = {s.name for s in owned_skills}

    required = job.skills if job else []
    matched = [s for s in required if s.name in owned_names]
    missing = [s for s in required if s.name not in owned_names]

    match_pct = round((len(matched) / len(required)) * 100) if required else 0

    # Recommend one course per missing skill
    recommendations = []
    for s in missing:
        course = Course.query.filter_by(skill_id=s.id).first()
        recommendations.append({"skill": s.name, "course": course})

    return render_template(
        "jobseeker_results.html",
        job=job, matched=matched, missing=missing,
        match_pct=match_pct, recommendations=recommendations,
    )


# ---------------------------------------------------------- Chatbot ----
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


@app.route("/api/chat", methods=["POST"])
def api_chat():
    if Anthropic is None:
        return jsonify({"error": "The 'anthropic' package isn't installed. Run: pip install anthropic"}), 500

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return jsonify({
            "error": "No API key configured. Set the ANTHROPIC_API_KEY environment variable "
                     "and restart the server — see the README for instructions."
        }), 500

    data = request.get_json(silent=True) or {}
    history = data.get("messages", [])  # [{role: "user"/"assistant", content: "..."}]

    if not history or not isinstance(history, list):
        return jsonify({"error": "No message provided."}), 400

    # Basic validation / trimming so a runaway client can't send an unbounded payload
    clean_history = []
    for m in history[-20:]:
        role = m.get("role")
        content = (m.get("content") or "")[:4000]
        if role in ("user", "assistant") and content.strip():
            clean_history.append({"role": role, "content": content})

    if not clean_history:
        return jsonify({"error": "No message provided."}), 400

    try:
        client = Anthropic(api_key=api_key)
        response = client.messages.create(
            model=CHAT_MODEL,
            max_tokens=600,
            system=CHAT_SYSTEM_PROMPT,
            messages=clean_history,
        )
        reply_text = "".join(
            block.text for block in response.content if getattr(block, "type", None) == "text"
        )
        return jsonify({"reply": reply_text})
    except Exception as e:
        return jsonify({"error": f"Something went wrong calling the AI service: {e}"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000, use_reloader=False)
