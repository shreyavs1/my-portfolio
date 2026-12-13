from pathlib import Path
from html import escape
import webbrowser
from urllib.parse import quote, urlsplit
import shutil

# Use your actual portfolio folder even when this script is in Downloads.
WINDOWS_PROJECT = Path(r"C:\Users\Shreya\Downloads\MY-PORTFOLIO\MY-PORTFOLIO")
SCRIPT_FOLDER = Path(__file__).resolve().parent
ROOT = WINDOWS_PROJECT if WINDOWS_PROJECT.is_dir() else SCRIPT_FOLDER
print(f"Portfolio folder: {ROOT}")

# =====================================================
# EDIT YOUR PERSONAL DETAILS HERE
# =====================================================

NAME = "Shreya VS"
ROLE = "Electronics & Communication Engineering Student"
TAGLINE = "Connecting hardware and software through practical engineering projects."

ABOUT = 'I\'m Shreya, an Electronics and Communication Engineering graduate from KLE Technological University. I enjoy building things that connect hardware with software, from microcontroller projects and PCB-based circuits to computer vision systems. I learn best by building, testing and improving, and I\'m looking to grow in embedded systems and real-time applications.'

CAREER_OBJECTIVE = "To build a career in the technology field where I can apply my engineering knowledge, develop practical solutions and continue learning through challenging projects."

COLLEGE = "KLE Technological University"
DEGREE = "B.E. in Electronics and Communication Engineering"
EDUCATION_PERIOD = "2022 – 2026"

EMAIL = "shreya.vikramsavanur@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/shreya--vs"
GITHUB = "https://github.com/shreyavs1"

# Keep your photo at IMAGES/MY PHOTO.jpg (inside this project folder).
PROFILE_IMAGE = "IMAGES/MY PHOTO.jpg"
# Optional: set an absolute Windows path using r"..." if your photo is elsewhere.
PROFILE_SOURCE = r"C:\Users\Shreya\Downloads\MY-PORTFOLIO\MY-PORTFOLIO\IMAGES\MY PHOTO.jpg"
# Add your resume as resume.pdf in this folder.

SKILLS = {
    "Programming Languages": ["Python", "Java", "C"],
    "AI & Machine Learning": ["Machine Learning", "Deep Learning", "CNN", "VGG16", "YOLOv8"],
    "Computer Vision": ["OpenCV", "Image Processing", "Object Detection", "Image Segmentation"],
    "Tools & Platforms": ["Git", "GitHub", "Google Cloud", "Roboflow", "VS Code"],
    "Other Areas": ["Embedded Systems", "IoT", "CMOS Design", "Verilog"]
}

PROJECTS = [{'title': 'Pothole Detection and Driver Alert System',
  'group': 'AI & Machine Learning / Computer Vision',
  'media_folder': 'PROJECTS/pothole',
  'category': 'COMPUTER VISION',
  'description': 'Developed a pothole detection system using YOLOv8 with cloud-based storage and '
                 'location-based mapping to support road safety and driver alerts.',
  'tech': 'Python | YOLOv8 | Firebase | Leaflet',
  'github': 'https://github.com/shreyavs1/Pothole-detection',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Smart Intersection with Infrastructure-Based Cooperative Perception',
  'group': 'AI & Machine Learning / Computer Vision',
  'media_folder': 'PROJECTS/adas',
  'category': 'AUTONOMOUS SYSTEMS',
  'description': 'Explored cooperative perception techniques for improving vehicle awareness and '
                 'intersection safety.',
  'tech': 'Computer Vision | ADAS | Deep Learning',
  'github': 'https://github.com/shreyavs1/Smart-Intersection-with-Infrastructure-Based-Cooperative-Perception',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Soil Type Classification Using CNN, VGG16 & Ensemble',
  'group': 'AI & Machine Learning / Computer Vision',
  'media_folder': 'PROJECTS/soil',
  'category': 'AI / MACHINE LEARNING',
  'description': 'Developed a deep learning model to classify soil types using CNN and VGG16 '
                 'architectures, with an ensemble approach to improve classification.',
  'tech': 'Python | CNN | VGG16 | Deep Learning',
  'github': 'https://github.com/shreyavs1/Soil-Type-Classification-Using-CNN-VGG16-Ensemble',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Marble Sorting Machine',
  'group': 'Embedded Systems & Electronics',
  'media_folder': 'PROJECTS/marble_sorting',
  'category': 'Semester 2',
  'description': 'Colour sensors identify red, yellow and white marbles. A DC motor drives the '
                 'conveyor belt, servo motors sort the marbles, and LEDs provide indications.',
  'tech': 'Arduino | Colour sensors | DC motor | Servo motors | LEDs',
  'github': 'https://github.com/shreyavs1/MARBEL-SORTING-MACHINE',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Automatic Cold Drink Bottle Filling System',
  'group': 'Embedded Systems & Electronics',
  'media_folder': 'PROJECTS/bottle_filling',
  'category': 'Semester 3',
  'description': 'Digital logic-based automation of 500 ml bottle filling using counters, timers '
                 'and seven-segment displays, with a stated throughput of 60 litres per hour.',
  'tech': '555 timer | 7490 counter | 7447 decoder | Seven-segment display',
  'github': 'https://github.com/shreyavs1/Automatic-Cold-Drink-Bottle-Filling-System',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Keypad Interfacing Using AT89S52',
  'group': 'Embedded Systems & Electronics',
  'media_folder': 'PROJECTS/keypad',
  'category': 'Semester 3',
  'description': '4×4 keypad interfacing with the AT89S52 (8051), including hardware '
                 'implementation, circuit design, simulation and PCB development.',
  'tech': 'AT89S52 | Embedded C | Keypad | PCB',
  'github': 'https://github.com/shreyavs1/Keypad-Interfacing-Using-AT89S52',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Smart Visitor Counter Using Piezoelectric Energy Harvesting',
  'group': 'Embedded Systems & Electronics',
  'media_folder': 'PROJECTS/visitor_counter',
  'category': 'Semester 4',
  'description': 'Visitor counting using piezoelectric energy from footsteps, analog signal '
                 'conditioning and digital display techniques.',
  'tech': 'Piezoelectric sensors | Seven-segment display',
  'github': 'https://github.com/shreyavs1/Piezoelectric-Visitor-Counter-System',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'ECG Stress Detection Using DSP',
  'group': 'Embedded Systems & Electronics',
  'media_folder': 'PROJECTS/ecg',
  'category': 'DIGITAL SIGNAL PROCESSING',
  'description': 'MATLAB-based ECG stress detection using DFT, FFT, STFT, Butterworth filtering, '
                 'HRV analysis and LF/HF ratio classification.',
  'tech': 'MATLAB | DSP | ECG | HRV',
  'github': 'https://github.com/shreyavs1/ECG-Stress-Detection-Using-DSP',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''},
 {'title': 'Peak Hour Rush – Design Thinking for Social Innovation',
  'group': 'Other Projects',
  'media_folder': 'PROJECTS/peak_hour',
  'category': 'SOCIAL INNOVATION',
  'description': 'Proposed additional ticket counters and tap-out systems to address peak-hour '
                 'BRTS congestion.',
  'tech': 'Design Thinking | Public Transport',
  'github': 'https://github.com/shreyavs1/Peak-Hour-Rush-DTSI',
  'presentation': '',
  'report': '',
  'demo': '',
  'project_link': ''}]

# Replace these examples with your actual details.
EXPERIENCE = [{'title': 'AI–ML Intern — KVB Green Energies',
  'duration': 'Jan 2026 – May 2026',
  'description': '',
  'bullets': ['Designed and deployed an end-to-end ML pipeline (data prep, training, evaluation, '
              'deployment) for a non-destructive quality grading system, taking it from prototype '
              'to a working Streamlit-based application.',
              'Trained and optimized deep learning models to classify product quality from visual '
              'features, focusing on model reliability and cost-effective inference.',
              'Built a real-time, user-facing interface for model inference and result '
              'visualization — the same backend-service pattern used to serve AI/LLM models in '
              'production.'],
  'live': 'https://mango-dashboard.onrender.com/'}]
CERTIFICATIONS = [('Python 101 for Data Science', 'IBM / Cognitive Class', '20 July 2024', 'Python.pdf'), ('The Complete SQL Bootcamp: Go from Zero to Hero', 'Udemy', '8 December 2025', 'Sql.pdf'), ('Introduction to IoT and Digital Transformation', 'Cisco Networking Academy', '12 July 2026', 'CISCO-IOT.pdf'), ('Cyber Security and Privacy — Elite', 'NPTEL / IIT Madras', 'July–October 2025', 'Cyber Security and Privacy.pdf'), ('Free Risk and Project Management Course With Certificate', 'Simplilearn SkillUp', '14 September 2026', 'Free Risk and Project management.pdf')]
ACHIEVEMENTS = [
    'Presented “Real-Time Pothole Detection and Mitigation System with GPS Mapping and Cloud Integration” at IEEE ICEI 2025, IIT Dharwad (Nov 2025).'
]

# =====================================================
# WEBSITE GENERATOR - NO NEED TO EDIT BELOW THIS LINE
# =====================================================

def clean(value):
    return escape(str(value).strip())

skill_icons = ["⌨", "◈", "◎", "⚙", "▣"]
skills_html = ""
for i, (category, items) in enumerate(SKILLS.items()):
    skills_html += f'<li><span class="expertise-icon" aria-hidden="true">{skill_icons[i % len(skill_icons)]}</span><div><strong>{clean(category)}</strong><small>{clean(" · ".join(items))}</small></div></li>'

# Put pictures into each project's media_folder.
# The folders are created automatically when you run this script.
def project_media(project):
    folder = ROOT / project["media_folder"]
    folder.mkdir(parents=True, exist_ok=True)
    pictures = []
    for file in sorted(folder.iterdir()):
        if file.is_file() and file.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".gif"):
            url = clean(quote(file.relative_to(ROOT).as_posix()))
            pictures.append(f'<img loading="lazy" src="{url}" alt="{clean(file.stem)}">')
    return '<div class="media-gallery">' + ''.join(pictures) + '</div>' if pictures else '<div class="media-placeholder">Project images</div>'

projects_html = ""
for group in ("AI & Machine Learning / Computer Vision", "Embedded Systems & Electronics", "Other Projects"):
    cards = ""
    for project in PROJECTS:
        if project["group"] != group:
            continue
        url = project["github"]
        github_button = f'<div class="media-docs"><a class="media-link" href="{clean(url)}" target="_blank" rel="noopener noreferrer">GitHub ↗</a></div>'
        cards += f'''
        <article class="project-card">
          <p class="project-category">{clean(project["category"])}</p>
          <h3>{clean(project["title"])}</h3>
          <p class="project-description">{clean(project["description"])}</p>
          <p class="project-tech">{clean(project["tech"])}</p>
          {project_media(project)}
          {github_button}
        </article>'''
    group_id = {"AI & Machine Learning / Computer Vision": "ai-ml", "Embedded Systems & Electronics": "embedded", "Other Projects": "other-projects"}[group]
    projects_html += f'<section id="{group_id}" class="project-group"><h3 class="group-title">{clean(group)}</h3><div class="projects-grid">{cards}</div></section>'

experience_html = ""
for item in EXPERIENCE:
    bullets = "".join(f"<li>{clean(point)}</li>" for point in item.get("bullets", []))
    live = clean(item.get("live", ""))
    link = f'<a class="button internship-live" href="{live}" target="_blank" rel="noopener noreferrer">View Live Application ↗</a>' if live else ""
    experience_html += f'''<article class="internship-entry"><h3>{clean(item["title"])}</h3>
    <p class="internship-date">{clean(item.get("duration", ""))}</p>
    <p>{clean(item.get("description", ""))}</p><ul>{bullets}</ul>{link}</article>'''

(ROOT / "CERTIFICATES").mkdir(exist_ok=True)
certification_html = ""
for title, issuer, date, filename in CERTIFICATIONS:
    path = ROOT / "CERTIFICATES" / filename
    link = f'<a class="button" href="{quote(path.relative_to(ROOT).as_posix())}" target="_blank" rel="noopener noreferrer">View Certificate ↗</a>' if path.is_file() else '<span class="certificate-missing">Add PDF to CERTIFICATES folder</span>'
    certification_html += f'<article class="certificate-card"><h4>{clean(title)}</h4><p>{clean(issuer)} · {clean(date)}</p>{link}</article>' 
achievement_html = "".join(f"<li>{clean(item)}</li>" for item in ACHIEVEMENTS)

def profile_markup():
    target = ROOT / PROFILE_IMAGE
    target.parent.mkdir(parents=True, exist_ok=True)
    candidates = [target, Path(PROFILE_SOURCE), ROOT / "assets/profile.jpg"]
    for folder in (ROOT / "IMAGES", ROOT / "assets"):
        if folder.is_dir():
            candidates.extend(f for f in sorted(folder.iterdir()) if f.is_file() and f.stem.lower().replace(" ", "").replace("_", "") in ("myphoto", "profile", "profilephoto") and f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
    for candidate in candidates:
        if candidate.is_file():
            if not candidate.is_relative_to(ROOT):
                destination = target.with_suffix(candidate.suffix.lower())
                shutil.copy2(candidate, destination)
                candidate = destination
            print(f"Profile photo found: {candidate}")
            return f'<img src="{clean(quote(candidate.relative_to(ROOT).as_posix()))}" alt="Profile photograph of {clean(NAME)}">'
    print(f"WARNING: Profile photo not found. Add your photo to {target}")
    return '<div class="photo-placeholder">Add your profile photo<br>IMAGES/MY PHOTO.jpg</div>'

html = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="__NAME__ - Personal portfolio">
<title>__NAME__ | Portfolio</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;scroll-behavior:smooth}
:root{--navy:#071426;--blue:#8bb8f0;--light:#142b49;--text:#c0cde0;--card:#10233d;--border:#263f60}
body{font-family:Arial,sans-serif;background:#08172b;color:#edf3fc;line-height:1.7}
.container{width:88%;max-width:1150px;margin:auto}
section{padding:85px 0;scroll-margin-top:80px}
.section-title{text-align:center;color:#f4f7ff;font-size:32px;margin-bottom:12px}
.section-subtitle{text-align:center;color:#aebed4;margin-bottom:45px}
header{background:#071426;box-shadow:0 2px 18px #0005;position:sticky;top:0;z-index:100;border-bottom:1px solid #1b3452}
.navbar{min-height:72px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.logo{color:#f4f7ff;font-size:18px;font-weight:600;text-decoration:none}
.nav-links{display:flex;gap:22px;list-style:none;flex-wrap:wrap}
.nav-links a{text-decoration:none;color:#c0cde0;font-size:14px;font-weight:bold}
.nav-links a:hover{color:#8bb8f0}
#home{min-height:590px;display:flex;align-items:center;background:linear-gradient(120deg,#071426,#102947)}
.hero{display:grid;grid-template-columns:.8fr 1.2fr;align-items:center;gap:75px}
.hero-label{color:#8bb8f0;font-weight:bold;letter-spacing:3px;font-size:13px}
.hero h1{font-size:clamp(38px,5vw,58px);color:#f4f7ff;margin:12px 0}
.hero h2{font-size:22px;color:#9fc4f2;margin-bottom:18px}
.hero p{color:#c0cde0;max-width:570px;margin-bottom:28px}
.hero-image{display:flex;justify-content:center;align-items:center}
.hero-intro{max-width:650px}
.hero-intro h1{font-size:clamp(36px,4vw,52px);color:#f4f7ff;margin:14px 0 22px}
.hero-intro p{color:#d1dced;font-size:19px;line-height:1.9;max-width:650px}
.hero-image img{width:330px;height:390px;object-fit:cover;object-position:center;border-radius:25px;border:6px solid #203b5d;box-shadow:0 14px 40px #0008}
.button{display:inline-block;background:#8bb8f0;color:#071426;text-decoration:none;padding:12px 24px;border-radius:7px;margin:5px 8px 5px 0;font-weight:bold;font-size:14px;transition:.3s}
.button:hover{background:#b4d3f7;transform:translateY(-3px)}
.button-outline{background:transparent;color:#dceaff;border:1px solid #8bb8f0}
.about-box{background:#10233d;padding:35px;border:1px solid #263f60;border-radius:14px;box-shadow:0 8px 28px #0003}
.about-box p{color:#c0cde0;margin-bottom:18px}
.education{background:#142b49;border-left:4px solid #8bb8f0;padding:20px;border-radius:8px;margin-top:20px}
.education h3{color:#eaf2ff}
#skills,#experience{background:#0b1d33}
.skills-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.skill-card{background:#10233d;padding:25px;border:1px solid #263f60;border-radius:12px;box-shadow:0 6px 22px #0003}
.skill-card h3{color:#edf3fc;margin-bottom:17px}
.skill-list{display:flex;flex-wrap:wrap;gap:10px}
.skill-badge{background:#1b385b;color:#dceaff;padding:7px 13px;border:1px solid #2b4b70;border-radius:5px;font-size:13px;font-weight:bold}
.projects-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:24px}
.project-card{background:#10233d;padding:28px;border-radius:13px;border:1px solid #263f60;box-shadow:0 6px 22px #0003;transition:.3s}
.project-card:hover{transform:translateY(-6px);border-color:#648dbb;box-shadow:0 12px 30px #0005}
.project-category{color:#8bb8f0;font-weight:bold;font-size:11px;letter-spacing:2px;margin-bottom:12px}
.project-card h3{color:#f1f6ff;font-size:20px;margin-bottom:12px}
.project-description{color:#c0cde0;font-size:14px;margin-bottom:18px}
.project-tech{color:#9fc4f2;font-size:12px;font-weight:bold;margin-bottom:18px}
.project-link{color:#a9cdf8;font-weight:bold;text-decoration:none}
.info-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.info-card{background:#10233d;padding:25px;border:1px solid #263f60;border-radius:12px;margin-bottom:18px}
.info-card h3{color:#edf3fc;margin-bottom:10px}
.info-card p,.info-card li{color:#c0cde0;font-size:14px}
.info-card ul{padding-left:20px}
.contact-box{background:linear-gradient(120deg,#102947,#17385d);border:1px solid #2b4b70;color:#fff;text-align:center;padding:50px 25px;border-radius:15px}
.contact-box h2{font-size:30px;margin-bottom:15px}
.contact-box p{color:#d0def0;margin-bottom:25px}
.contact-links{display:flex;justify-content:center;flex-wrap:wrap;gap:15px}
.contact-links a{color:#eaf2ff;text-decoration:none;border:1px solid #7899bf;padding:10px 17px;border-radius:6px;font-size:14px}
.contact-links a:hover{background:#24466c}
footer{text-align:center;background:#050e1b;color:#aebed4;padding:22px;font-size:13px}
@media(max-width:800px){
.navbar{flex-direction:column;padding:15px 0;gap:12px}
.nav-links{justify-content:center;gap:12px}
.nav-links a{font-size:12px}
.hero{grid-template-columns:1fr;text-align:center;gap:35px}
.hero-intro{margin:auto}
.hero-intro p{margin-left:auto;margin-right:auto;font-size:16px}
.hero-image img{width:230px;height:270px}
.skills-grid,.projects-grid,.info-grid{grid-template-columns:1fr}
section{padding:60px 0}
}
.social-links{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.social-links a{display:inline-flex;align-items:center;justify-content:center;padding:10px 22px;border:1px solid #8bb8f0;border-radius:7px;color:#dceaff;text-decoration:none;font-size:14px;font-weight:bold;transition:.2s}
.social-links a:hover,.social-links a:focus-visible{background:#8bb8f0;color:#071426}
@media(max-width:800px){.social-links{justify-content:center}}

/* Compact skills and separate project galleries */
#skills{padding:34px 0 38px}
#skills .section-title{font-size:28px;margin-bottom:4px}
#skills .section-subtitle{margin-bottom:18px;font-size:14px}
.skills-grid{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.skill-card{padding:13px 15px;border-radius:9px}
.skill-card h3{font-size:15px;margin-bottom:8px}
.skill-list{gap:5px}
.skill-badge{padding:3px 8px;font-size:12px}
.project-group{margin:0 0 48px}
.group-title{font-size:24px;color:#9fc4f2;border-bottom:1px solid #263f60;padding-bottom:12px;margin-bottom:20px}
.media-placeholder{min-height:160px;display:grid;place-items:center;border:1px dashed #52749b;border-radius:9px;background:#0b1d33;color:#aebed4;font-size:14px;text-align:center;padding:12px}
.media-gallery{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.media-gallery img:only-child{grid-column:1/-1}
.media-gallery img{width:100%;height:180px;object-fit:contain;background:#071426;border-radius:8px;display:block}
.media-docs{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.media-link{display:inline-block;border:1px solid #7899bf;border-radius:6px;padding:7px 12px;color:#dceaff;text-decoration:none;font-size:13px;overflow-wrap:anywhere}
.media-link:hover{background:#24466c}
@media(max-width:800px){.skills-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:480px){.skills-grid,.media-gallery{grid-template-columns:1fr}}

/* Compact expertise list within About Me */
#home{padding:40px 0;min-height:calc(100vh - 72px)}
.hero{gap:55px}
.hero-intro h1{font-size:clamp(30px,3.5vw,44px);margin:0 0 12px}
.hero-intro p{font-size:16px;line-height:1.65;margin-bottom:14px}
.project-group{padding:24px 0;scroll-margin-top:90px}
.expertise{margin-top:20px}
.expertise h2{color:#46c6de;font-size:17px;letter-spacing:1px;margin-bottom:10px}
.expertise ul{list-style:none;display:grid;gap:8px}
.expertise li{display:flex;align-items:flex-start;gap:12px;text-align:left}
.expertise-icon{color:#46c6de;font-size:21px;width:24px;flex-shrink:0;line-height:1.3}
.expertise strong{font-size:15px;font-weight:500;color:#e0e8f4}
.expertise small{display:block;font-size:12px;color:#aebed4;line-height:1.45}
@media(max-width:800px){#home{padding:35px 0;min-height:auto}.hero{gap:25px}.expertise{max-width:550px;margin:20px auto 0}.expertise h2{text-align:left}}
.pending{opacity:.65;border-style:dashed}.links-heading{font-size:14px;color:#9fc4f2;margin-top:12px}.photo-placeholder{width:min(330px,100%);min-height:270px;display:grid;place-content:center;text-align:center;border:2px dashed #52749b;border-radius:25px;color:#aebed4}
#experience{min-height:calc(100vh - 72px)}
@media(max-width:800px){#experience{min-height:auto}}
.internship-date{color:#8bb8f0!important;font-weight:bold;margin-bottom:16px}.internship-entry li{margin-bottom:12px}.internship-live{margin-top:16px}.internship-entry h3{font-size:22px}#experience .info-grid{grid-template-columns:1fr}
.certificate-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px;margin-top:16px}.certificate-card{border:1px solid #35577f;border-radius:12px;padding:16px;display:flex;flex-direction:column;align-items:flex-start;gap:10px}.certificate-card h4{color:#e4efff;font-size:16px}.certificate-card p{font-size:14px;flex:1}.certificate-missing{font-size:13px;color:#8bb8f0}
</style>
</head>
<body>
<header><div class="container navbar">
<a class="logo" href="#home">__NAME__</a>
<ul class="nav-links">
<li><a href="#home">About Me</a></li>
<li><a href="#experience">Experience</a></li>
<li><a href="#ai-ml">AI / ML &amp; Computer Vision</a></li>
<li><a href="#embedded">Embedded Systems</a></li>
<li><a href="#other-projects">Other Projects</a></li>
</ul></div></header>

<section id="home"><div class="container hero">
<div class="hero-image">__PROFILE_MARKUP__</div>
<div class="hero-intro">
<h1>About Me</h1>
<p>__ABOUT__</p>
<div class="social-links">
<a href="__GITHUB__" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
<a href="__LINKEDIN__" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
<a href="https://mail.google.com/mail/u/0/?view=cm&amp;fs=1&amp;to=__EMAIL__&amp;tf=1" target="_blank" rel="noopener noreferrer">Gmail ✉</a>
</div>
<div class="expertise"><h2>Technical Skills</h2><ul>__SKILLS__</ul></div>
</div>
</div></section>

<section id="experience"><div class="container">
<h2 class="section-title">Experience &amp; Achievements</h2>
<p class="section-subtitle">My learning journey and accomplishments</p>
<div class="info-grid"><div>
<div class="info-card"><h3>Internships &amp; Experience</h3>__EXPERIENCE__</div>
<div class="info-card"><h3>Certifications</h3><div class="certificate-grid">__CERTIFICATIONS__</div></div>
</div><div class="info-card"><h3>Conference Presentations</h3>
<ul>__ACHIEVEMENTS__</ul></div></div></div></section>

<section id="projects"><div class="container">
<h2 class="section-title">My Projects</h2>
<p class="section-subtitle">Projects across AI, ML, Computer Vision and Engineering</p>
__PROJECTS__</div></section>

<footer><p>© 2026 __NAME__ | Personal Portfolio</p><p>Designed and developed using Python.</p></footer>
</body></html>'''

replacements = {
    "__NAME__": clean(NAME),
    "__PROFILE_MARKUP__": profile_markup(),
    "__ROLE__": clean(ROLE),
    "__TAGLINE__": clean(TAGLINE),
    "__ABOUT__": clean(ABOUT),
    "__OBJECTIVE__": clean(CAREER_OBJECTIVE),
    "__DEGREE__": clean(DEGREE),
    "__COLLEGE__": clean(COLLEGE),
    "__PERIOD__": clean(EDUCATION_PERIOD),
    "__SKILLS__": skills_html,
    "__PROJECTS__": projects_html,
    "__EXPERIENCE__": experience_html,
    "__CERTIFICATIONS__": certification_html,
    "__ACHIEVEMENTS__": achievement_html,
    "__EMAIL__": clean(EMAIL),
    "__LINKEDIN__": clean(LINKEDIN),
    "__GITHUB__": clean(GITHUB)
}

for key, value in replacements.items():
    html = html.replace(key, value)

folder = ROOT
(folder / "assets").mkdir(exist_ok=True)
website_file = folder / "index.html"
website_file.write_text(html, encoding="utf-8")

print("\\n====================================")
print("YOUR PORTFOLIO WEBSITE IS READY!")
print("====================================")
print(f"Website: {website_file}")
print(f"Certificates folder: {ROOT / 'CERTIFICATES'}")

print("====================================")

webbrowser.open(website_file.as_uri())
