"""
Populates the database with mock/sample data representative of the
Sri Lankan education & labour market context. Replace with real
scraped/collected data later (job boards, TVEC catalog, MOE stats).
"""
from app import create_app
from models import db, Stream, CareerField, Pathway, Skill, Job, Course

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    # ---------------- Streams ----------------
    streams = {
        "Physical Science": Stream(name="Physical Science", description="Maths, Physics, Chemistry — engineering & IT routes"),
        "Biological Science": Stream(name="Biological Science", description="Bio, Chemistry, Physics — medicine & health-sciences routes"),
        "Commerce": Stream(name="Commerce", description="Accounting, Business Studies, Economics — business & finance routes"),
        "Arts": Stream(name="Arts", description="Humanities & social sciences — media, law, education, design routes"),
        "Technology": Stream(name="Technology", description="Engineering Tech / Bio-systems Tech — applied tech routes"),
    }
    for s in streams.values():
        db.session.add(s)
    db.session.flush()

    # ---------------- Career Fields ----------------
    fields = [
        CareerField(name="Software Engineering", stream=streams["Physical Science"],
                    description="Building software products and systems.",
                    demand_level="High", avg_entry_salary=95000,
                    growth_note="~20,000 new IT jobs expected in 2026; one of the fastest-growing sectors."),
        CareerField(name="Data Analytics", stream=streams["Physical Science"],
                    description="Turning data into business/operational decisions.",
                    demand_level="High", avg_entry_salary=90000,
                    growth_note="Rising demand as firms digitise; still a shallow local talent pool."),
        CareerField(name="Civil Engineering", stream=streams["Physical Science"],
                    description="Infrastructure, construction & structural design.",
                    demand_level="Medium", avg_entry_salary=80000,
                    growth_note="Boosted by Colombo Port City & Megapolis infrastructure projects."),
        CareerField(name="Medicine", stream=streams["Biological Science"],
                    description="Clinical practice as a doctor.",
                    demand_level="Medium", avg_entry_salary=100000,
                    growth_note="Stable demand; extremely limited state university intake."),
        CareerField(name="Nursing & Allied Health", stream=streams["Biological Science"],
                    description="Nursing, physiotherapy, medical lab sciences.",
                    demand_level="High", avg_entry_salary=70000,
                    growth_note="High local demand plus strong overseas migration demand."),
        CareerField(name="Accounting & Finance", stream=streams["Commerce"],
                    description="Corporate finance, audit, accounting.",
                    demand_level="Medium", avg_entry_salary=75000,
                    growth_note="Steady demand; professional qualifications (CIMA/ACCA) valued highly."),
        CareerField(name="Business Management / Marketing", stream=streams["Commerce"],
                    description="Management, marketing & operations roles.",
                    demand_level="Medium", avg_entry_salary=70000,
                    growth_note="Broad field; outcomes vary a lot by specialisation and employer."),
        CareerField(name="Digital Marketing", stream=streams["Commerce"],
                    description="Social media, SEO, performance marketing.",
                    demand_level="High", avg_entry_salary=65000,
                    growth_note="Growing fast with e-commerce & BPO/outsourcing sector growth."),
        CareerField(name="Media & Communications", stream=streams["Arts"],
                    description="Journalism, content, broadcast media.",
                    demand_level="Low", avg_entry_salary=55000,
                    growth_note="Competitive field with limited formal openings."),
        CareerField(name="Law", stream=streams["Arts"],
                    description="Legal practice & corporate law.",
                    demand_level="Medium", avg_entry_salary=70000,
                    growth_note="Stable but entry via Law College is highly competitive."),
        CareerField(name="Tourism & Hospitality Management", stream=streams["Arts"],
                    description="Hotel, travel & hospitality operations.",
                    demand_level="High", avg_entry_salary=60000,
                    growth_note="One of the fastest-recovering sectors driving 2026 growth."),
        CareerField(name="Mechanical / Engineering Technology", stream=streams["Technology"],
                    description="Applied engineering & technician-level roles.",
                    demand_level="Medium", avg_entry_salary=68000,
                    growth_note="Manufacturing & export-zone factories (e.g. Katunayake) hiring steadily."),
    ]
    for f in fields:
        db.session.add(f)
    db.session.flush()

    by_name = {f.name: f for f in fields}

    # ---------------- Pathways ----------------
    pathways = [
        # Software Engineering
        Pathway(career_field=by_name["Software Engineering"], pathway_type="State University",
                duration_years=4, cost_estimate="Free", admission_difficulty="High",
                notes="Z-score cutoffs are very competitive; limited intake nationwide."),
        Pathway(career_field=by_name["Software Engineering"], pathway_type="Foundation + Private/International Degree",
                duration_years=3.5, cost_estimate="LKR 1.5M - 3M total", admission_difficulty="Low",
                notes="1-yr foundation then affiliated UK/AU degree; faster entry, no A/L result cutoff, but tuition cost."),
        Pathway(career_field=by_name["Software Engineering"], pathway_type="TVEC / NVQ Diploma",
                duration_years=2, cost_estimate="Low / subsidised", admission_difficulty="Low",
                notes="Faster route to junior developer / QA roles; strong for hands-on, cost-sensitive students."),
        # Data Analytics
        Pathway(career_field=by_name["Data Analytics"], pathway_type="State University",
                duration_years=4, cost_estimate="Free", admission_difficulty="High", notes="Via Statistics/CS degree programmes."),
        Pathway(career_field=by_name["Data Analytics"], pathway_type="Private University",
                duration_years=3, cost_estimate="LKR 2M - 4M total", admission_difficulty="Medium",
                notes="Direct BSc programmes available without A/L stream restriction in some cases."),
        # Civil Engineering
        Pathway(career_field=by_name["Civil Engineering"], pathway_type="State University",
                duration_years=4, cost_estimate="Free", admission_difficulty="High", notes="Engineering faculty entry very competitive."),
        Pathway(career_field=by_name["Civil Engineering"], pathway_type="TVEC / NVQ Diploma",
                duration_years=2, cost_estimate="Low / subsidised", admission_difficulty="Low",
                notes="Technician-level entry into construction/infrastructure projects."),
        # Medicine
        Pathway(career_field=by_name["Medicine"], pathway_type="State University",
                duration_years=5, cost_estimate="Free", admission_difficulty="High", notes="Extremely limited intake; top Z-scores only."),
        Pathway(career_field=by_name["Medicine"], pathway_type="Private Medical Degree",
                duration_years=5, cost_estimate="LKR 15M+ total", admission_difficulty="Medium",
                notes="High cost; SLMC registration status should be verified before enrolling."),
        # Nursing
        Pathway(career_field=by_name["Nursing & Allied Health"], pathway_type="State University / Govt. Nursing School",
                duration_years=3, cost_estimate="Free / low cost", admission_difficulty="Medium", notes="Govt schools of nursing widely available."),
        Pathway(career_field=by_name["Nursing & Allied Health"], pathway_type="Private Diploma",
                duration_years=3, cost_estimate="LKR 1M - 2M total", admission_difficulty="Low",
                notes="Often paired with overseas placement support programmes."),
        # Accounting & Finance
        Pathway(career_field=by_name["Accounting & Finance"], pathway_type="Professional Qualification (CIMA/ACCA)",
                duration_years=3, cost_estimate="LKR 800K - 1.5M total", admission_difficulty="Low",
                notes="Can start directly after A/L; industry-recognised, no degree required first."),
        Pathway(career_field=by_name["Accounting & Finance"], pathway_type="State University",
                duration_years=4, cost_estimate="Free", admission_difficulty="High", notes="Via Commerce/Management faculties."),
        # Business Management
        Pathway(career_field=by_name["Business Management / Marketing"], pathway_type="Foundation + Private/International Degree",
                duration_years=3.5, cost_estimate="LKR 1.5M - 3M total", admission_difficulty="Low", notes="Common route for O/L-only or A/L-repeat students."),
        # Digital Marketing
        Pathway(career_field=by_name["Digital Marketing"], pathway_type="Certification / Online Courses",
                duration_years=0.5, cost_estimate="Low", admission_difficulty="Low",
                notes="Fast entry route; portfolio matters more than formal credentials."),
        # Media
        Pathway(career_field=by_name["Media & Communications"], pathway_type="State University",
                duration_years=4, cost_estimate="Free", admission_difficulty="Medium", notes="Via Mass Communication degree programmes."),
        # Law
        Pathway(career_field=by_name["Law"], pathway_type="Sri Lanka Law College",
                duration_years=3, cost_estimate="Low", admission_difficulty="High", notes="Entrance exam is the main bottleneck, not A/L stream."),
        # Tourism
        Pathway(career_field=by_name["Tourism & Hospitality Management"], pathway_type="TVEC / SLITHM Diploma",
                duration_years=2, cost_estimate="Low / subsidised", admission_difficulty="Low",
                notes="Strong placement pipeline into hotels & resorts amid tourism sector recovery."),
        # Mechanical / Eng Tech
        Pathway(career_field=by_name["Mechanical / Engineering Technology"], pathway_type="TVEC / NVQ Diploma",
                duration_years=2, cost_estimate="Low / subsidised", admission_difficulty="Low",
                notes="Direct route into manufacturing & export-zone factory technician roles."),
    ]
    for p in pathways:
        db.session.add(p)

    # ---------------- Skills ----------------
    skill_names = {
        "Python": "Technical", "SQL": "Technical", "Data Analysis": "Technical",
        "Excel": "Tool", "Digital Marketing": "Technical", "SEO": "Technical",
        "English Communication": "Language", "Customer Service": "Soft",
        "Accounting Fundamentals": "Technical", "Financial Modelling": "Technical",
        "AutoCAD": "Tool", "Project Management": "Soft", "UI/UX Design": "Technical",
        "Cloud Computing (AWS/Azure)": "Technical", "JavaScript": "Technical",
        "Hospitality Operations": "Technical", "Sales & Negotiation": "Soft",
        "Report Writing": "Soft", "Team Leadership": "Soft",
    }
    skills = {name: Skill(name=name, category=cat) for name, cat in skill_names.items()}
    for sk in skills.values():
        db.session.add(sk)
    db.session.flush()

    # ---------------- Jobs (labour-market side, used by Job-seeker section) ----------------
    jobs_data = [
        ("Junior Software Developer", "IT", "Colombo", "High", 110000,
         ["Python", "SQL", "JavaScript", "English Communication"]),
        ("Data Analyst", "IT / BPO", "Colombo", "High", 100000,
         ["SQL", "Data Analysis", "Excel", "English Communication"]),
        ("Digital Marketing Executive", "Marketing / E-commerce", "Colombo", "High", 75000,
         ["Digital Marketing", "SEO", "English Communication", "Report Writing"]),
        ("Accounts Executive", "Finance", "Colombo", "Medium", 80000,
         ["Accounting Fundamentals", "Excel", "Financial Modelling"]),
        ("Hotel Front Office Executive", "Tourism", "Galle", "High", 65000,
         ["Hospitality Operations", "English Communication", "Customer Service"]),
        ("Site Engineer (Junior)", "Construction", "Colombo", "Medium", 95000,
         ["AutoCAD", "Project Management", "Report Writing"]),
        ("Cloud Support Engineer", "IT", "Colombo", "High", 130000,
         ["Cloud Computing (AWS/Azure)", "Python", "English Communication"]),
        ("Customer Relations Officer (BPO)", "BPO / Outsourcing", "Colombo", "High", 70000,
         ["Customer Service", "English Communication", "Sales & Negotiation"]),
        ("Production Supervisor", "Manufacturing", "Katunayake", "Medium", 85000,
         ["Team Leadership", "Report Writing", "Project Management"]),
        ("UI/UX Designer", "IT", "Colombo", "Medium", 105000,
         ["UI/UX Design", "English Communication", "Report Writing"]),
    ]
    for title, sector, region, demand, salary, req_skills in jobs_data:
        job = Job(title=title, sector=sector, region=region, demand_level=demand, avg_salary=salary)
        job.skills = [skills[s] for s in req_skills]
        db.session.add(job)

    # ---------------- Courses (mapped to skills, mix of TVEC / online / certification) ----------------
    courses_data = [
        ("Python for Everybody", "Online (Coursera)", "Python", "2 months", "Free - Low", "Online"),
        ("NVQ Level 4 - Information & Communication Technology", "TVEC", "SQL", "6 months", "Subsidised", "TVEC"),
        ("Google Data Analytics Certificate", "Online (Google/Coursera)", "Data Analysis", "3-4 months", "Low", "Certification"),
        ("Excel Skills for Business", "Online (Coursera)", "Excel", "1 month", "Free - Low", "Online"),
        ("Digital Marketing Diploma", "SLIIT / IDM Sri Lanka", "Digital Marketing", "4 months", "Medium", "Certification"),
        ("SEO Fundamentals", "Online (HubSpot Academy)", "SEO", "2 weeks", "Free", "Online"),
        ("Spoken English & Workplace Communication", "British Council Sri Lanka", "English Communication", "3 months", "Medium", "Certification"),
        ("Customer Service Excellence", "TVEC", "Customer Service", "1 month", "Subsidised", "TVEC"),
        ("Certificate in Accounting & Finance (CA Sri Lanka Foundation)", "CA Sri Lanka", "Accounting Fundamentals", "6 months", "Medium", "Certification"),
        ("Financial Modelling with Excel", "Online (Udemy)", "Financial Modelling", "1 month", "Low", "Online"),
        ("AutoCAD for Civil Engineering", "TVEC / Vocational Training Authority", "AutoCAD", "3 months", "Subsidised", "TVEC"),
        ("Project Management Fundamentals", "Online (Coursera / PMI)", "Project Management", "1 month", "Low", "Online"),
        ("UI/UX Design Specialisation", "Online (Coursera - Google)", "UI/UX Design", "3 months", "Low", "Online"),
        ("AWS Cloud Practitioner", "Online (AWS Training)", "Cloud Computing (AWS/Azure)", "6 weeks", "Free - Low", "Certification"),
        ("JavaScript Fundamentals", "Online (freeCodeCamp)", "JavaScript", "2 months", "Free", "Online"),
        ("Hospitality & Tourism Management Diploma", "SLITHM", "Hospitality Operations", "1-2 years", "Subsidised", "TVEC"),
        ("Sales & Negotiation Skills Workshop", "NIBM", "Sales & Negotiation", "2 weeks", "Low", "Certification"),
        ("Business Report Writing", "Online (Coursera)", "Report Writing", "2 weeks", "Free", "Online"),
        ("Supervisory & Team Leadership Skills", "NAITA", "Team Leadership", "1 month", "Subsidised", "TVEC"),
    ]
    for name, provider, skill_name, duration, cost, ctype in courses_data:
        db.session.add(Course(name=name, provider=provider, skill_id=skills[skill_name].id,
                               duration=duration, cost=cost, course_type=ctype))

    db.session.commit()
    print("Database seeded successfully.")
    print(f"Streams: {Stream.query.count()}, Fields: {CareerField.query.count()}, "
          f"Pathways: {Pathway.query.count()}, Skills: {Skill.query.count()}, "
          f"Jobs: {Job.query.count()}, Courses: {Course.query.count()}")
