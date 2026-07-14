from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ---------- Association table for Job <-> Skill (many-to-many) ----------
job_skills = db.Table(
    "job_skills",
    db.Column("job_id", db.Integer, db.ForeignKey("job.id"), primary_key=True),
    db.Column("skill_id", db.Integer, db.ForeignKey("skill.id"), primary_key=True),
)


class Stream(db.Model):
    """A/L subject stream, e.g. Science, Commerce, Arts, Technology."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    description = db.Column(db.String(300))
    fields = db.relationship("CareerField", backref="stream", lazy=True)


class CareerField(db.Model):
    """A career field reachable from a stream, e.g. Software Engineering."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    stream_id = db.Column(db.Integer, db.ForeignKey("stream.id"), nullable=False)
    description = db.Column(db.String(400))
    demand_level = db.Column(db.String(20))       # High / Medium / Low
    avg_entry_salary = db.Column(db.Integer)       # LKR / month, approx
    growth_note = db.Column(db.String(300))
    pathways = db.relationship("Pathway", backref="career_field", lazy=True)


class Pathway(db.Model):
    """One route into a career field: state uni, private uni, TVEC, foundation..."""
    id = db.Column(db.Integer, primary_key=True)
    career_field_id = db.Column(db.Integer, db.ForeignKey("career_field.id"), nullable=False)
    pathway_type = db.Column(db.String(60), nullable=False)   # State University / Private University / Foundation / TVEC / Direct Entry
    duration_years = db.Column(db.Float)
    cost_estimate = db.Column(db.String(80))       # e.g. "Free", "LKR 800,000 - 1.5M"
    admission_difficulty = db.Column(db.String(20))  # High / Medium / Low
    notes = db.Column(db.String(300))


class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(60))   # Technical / Soft / Language / Tool
    courses = db.relationship("Course", backref="skill", lazy=True)


class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    sector = db.Column(db.String(80))
    region = db.Column(db.String(80))
    demand_level = db.Column(db.String(20))
    avg_salary = db.Column(db.Integer)
    skills = db.relationship("Skill", secondary=job_skills, backref="jobs")


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    provider = db.Column(db.String(120))
    skill_id = db.Column(db.Integer, db.ForeignKey("skill.id"), nullable=False)
    duration = db.Column(db.String(60))
    cost = db.Column(db.String(60))
    course_type = db.Column(db.String(40))   # TVEC / Online / Certification / University
