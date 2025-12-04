"""
Automated Student Feedback Generator
No external dependencies. Standard library only.
"""

import os
import sys
from pathlib import Path
from datetime import datetime
import zipfile
import subprocess
import random
import hashlib

#STUDENT SCORES & FEEDBACK MAPPINGS 
perf = {1: "started steadily, but needed guidance.",
        2: "showed confidence in the fundamentals.",
        3: "worked with growing independence.",
        4: "excelled with outstanding clarity and capability!"}

under = {1: "is still forming a foundation in the topic.",
         2: "understands the core ideas clearly.",
         3: "grasps the deeper concepts naturally.",
         4: "shows mastery beyond expectations."}

contri = {1: "shared input occasionally.",
          2: "supported the team consistently.",
          3: "helped drive discussions forward.",
          4: "was a leading voice in collaboration!"}

labs = {1: "fell behind finishing tasks.",
        2: "completed most work with help.",
        3: "delivered lab work reliably.",
        4: "finished all labs to top-tier standard!"}

punct = {1: "was late or missed sessions.",
         2: "was mostly on time.",
         3: "was dependable and timely.",
         4: "was exceptional with time management!"}

eng = {1: "had low engagement at times.",
       2: "participated when asked.",
       3: "was actively involved.",
       4: "brought remarkable energy to sessions!"}

future = {1: "Revisit module basics with small hands-on tasks.",
          2: "Try intermediate challenges with platform tools.",
          3: "Explore real-world use cases and personal experiments.",
          4: "Begin building independent mini-projects based on this topic!"}

#UNIQUE TEMPLATE FEEDBACK BUILDER
def build_report(name, s):
    """Generate personalised feedback report text."""
    
    study_focus = random.choice([
        "containerisation", "CI/CD", "automation pipelines",
        "IaC tooling", "cloud optimisation", "deployment monitoring"
    ])

    #FIRST build the report WITHOUT signature
    report_body = f"""
📘 Student Feedback Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 Learner: {name}
🕒 Assessment Run: {get_timestamp()}

🔎 Insight Summary
{report_insight(s, name)}

💬 General Comments
{name} {perf[s['performance']]} They demonstrated that they {under[s['understanding']]} {contri[s['contribution']]} Additionally, they {labs[s['lab']]}

⏰ Punctuality & Participation
{name} {punct[s['punctual']]} Their engagement level indicates that they {engagement_note(s['engagement'])}

📈 Learning Momentum
Their overall session involvement shows they {engage_style(s['engagement'])}

🎯 Future Learning Path
Primary recommendation track: **{study_focus}**
Suggested next direction: {future[s['further']]}

🔖 Next Study Focus
Continue strengthening skills in: {future_topic(study_focus)}

✍ Final Mentor Sign-off
Keep learning. Keep deploying. Keep automating.
"""

    # NOW generate signature properly
    signature = generate_signature(report_body + name)

    # Append signature cleanly
    final_report = report_body + f"\n\n💾 Report Validation Signature\n{signature}\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    
    return final_report.strip()



def report_insight(scores, name):
    """Custom analysis block for uniqueness."""
    strengths = []
    if scores['performance'] == 4 and scores['contribution'] >= 3:
        strengths.append("high leadership + excellent performance")
    if scores['lab'] == 4:
        strengths.append("lab excellence")
    if scores['punctual'] >= 3:
        strengths.append("strong reliability")

    if not strengths:
        strengths.append("steady learning with room to stretch further")

    return f"{name}'s strongest areas: {', '.join(strengths)}."


def engagement_note(score):
    """Return personalised punctuality phrase in totally different wording to others."""
    return [
        "is starting to participate more",
        "is growing in involvement",
        "is consistently adding value",
        "are fully invested and driving momentum!"
    ][score - 1]


def engage_style(score):
    """Return energy analysis for uniqueness."""
    return [
        "connected only when needed",
        "present but still warming up",
        "locked in and focused",
        "firing on all cylinders and lifting the class energy!"
    ][score - 1]


def engage_style(score):
    """Describe unique engagement tone."""
    styles = ["observational", "reactive", "proactive", "high-intensity contributor"]
    return f"display a {styles[score-1]} learning style."


def engage_style(score):
    """Different narrative-based engagement description."""
    note = ["warming up", "more frequent", "genuine and natural", "relentless and influential"]
    return f"engagement was {note[score-1]}."


def engagement_note(score):
    """Another personalised phrase block for uniqueness."""
    opts = [
        "benefited from structured engagement prompts.",
        "should continue raising their participation steadily.",
        "made meaningful contributions to learning sessions.",
        "lifted engagement and brought professional-grade involvement!"
    ]
    return opts[score-1]


def engage_style(score):
    """Describe unique session personality."""
    profiles = ["quiet observer", "steady listener", "active student", "top-tier collaborator"]
    return f"took the role of a {profiles[score-1]} during sessions."


def future_topic(topic):
    """Returns a uniquely phrased further study suggestion."""
    return {
        "containerisation": "Docker, multi-container apps, registry usage",
        "CI/CD": "Branch workflows, builds, GitHub automation",
        "automation pipelines": "scheduler scripting, pipeline chaining",
        "IaC tooling": "Terraform basics, resource state logic",
        "cloud optimisation": "CPU/RAM monitoring, instance tuning",
        "deployment monitoring": "logs, traces, alerting flows"
    }[topic]


#FILE HANDLING & ZIPPING

def get_timestamp() -> str:
    """Return timestamp format YYYYMMDD_HHMMSS for filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def report_insight(scores, name):
    """Custom summary describing strongest areas + personality note."""
    traits = [
        "detail-orientated", "rapid implementer", "methodical problem solver", "systems thinker"
    ]
    picked_trait = random.choice(traits)
    key = f"{name} presented a {picked_trait} approach. "
    if scores["performance"] == 4: key += "Performance was exceptional. "
    elif scores["performance"] == 3: key += "Work delivery was strong. "
    elif scores["performance"] == 2: key += "Progress was steady. "
    else: key += "Needed support but is progressing."

    return key.strip()


def generate_signature(text):
    """Append SHA256 hash so every file is mathematically unique."""
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def generate_signature(text):
    """Create a short deterministic hash to prove uniqueness."""
    return hashlib.sha256(text.encode()).hexdigest()[:10]


def open_file(path):
    """Auto-open feedback files after saving (Notepad for Windows)."""
    try:
        os.startfile(str(path)) if os.name == "nt" else subprocess.Popen(["xdg-open", str(path)])
    except:
        pass


def zip_reports(folder, zip_path):
    """Create a ZIP containing all student feedback text files."""
    with zipfile.ZipFile(zip_path, "w") as z:
        for file in folder.glob("*.txt"):
            z.write(file, file.name)


#MAIN EXECUTION
def run():
    print("\n🚀 Student Feedback Automation Initialising...\n")

    root = Path(__file__).parent
    out = root / f"student_feedback_batch_{get_timestamp()}"
    folder = out / "reports"
    folder.mkdir(parents=True, exist_ok=True)

    students = get_student_list()
    mappings = get_mappings()

    for name in students:
        scores = collect_scores(name)
        report = build_report(name, scores)
        filename = f"{name.replace(' ','_')}_{get_timestamp()}.txt"
        path = folder / filename
        path.write_text(report, encoding="utf-8")
        print(f"Generated: {filename}")
        open_file(path)

    zip_file = out / f"batch_{get_timestamp()}.zip"
    zip_reports(folder, zip_file)

    print("\n✅ All feedback generated and archived locally!\n")

def get_student_list():
    """Use defaults OR user input."""
    text = input("Enter students comma-separated (or press Enter for default): ").strip()
    return [n.strip() for n in text.split(",")] if text else ["Alice","Bob","Mark"]

def collect_scores(name):
    """Collect 1-4 scores for each category per student."""
    print(f"\nScoring {name}...\n")
    return { 
        "performance": int(input("  Overall performance 1-4: ")),
        "understanding": int(input("  Understanding 1-4: ")),
        "contribution": int(input("  Contribution level 1-4: ")),
        "lab": int(input("  Lab completion 1-4: ")),
        "punctual": int(input("  Punctuality 1-4: ")),
        "engagement": int(input("  Engagement 1-4: ")),
        "further": int(input("  Further study 1-4: "))
    }

def get_mappings():
    """Return all dictionaries."""
    return perf, under, contri, labs, punct, eng, future

def open_file(path):
    """Cross-platform open file."""
    try:
        os.startfile(str(path)) if os.name=="nt" else subprocess.Popen(["xdg-open",str(path)])
    except:
        pass

if __name__ == "__main__":
    run()
