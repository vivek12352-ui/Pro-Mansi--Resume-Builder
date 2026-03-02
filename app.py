import streamlit as st
import io

# ─── PAGE CONFIG ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Pro Mansi's Resume Builder",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');
  html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
  .stApp{background:linear-gradient(135deg,#0f0c29,#302b63,#24243e);min-height:100vh}
  .main-title{font-family:'Playfair Display',serif;font-size:2rem;font-weight:700;
    background:linear-gradient(135deg,#f8cdda,#1d9bf0,#f8cdda);
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;
    text-align:center;padding:.6rem 0 .1rem;letter-spacing:-1px}
  .section-header{font-family:'Playfair Display',serif;font-size:1.2rem;color:#f8cdda;
    border-bottom:1px solid rgba(248,205,218,.3);padding-bottom:.3rem;margin-bottom:.8rem}
  .step-badge{background:linear-gradient(135deg,#1d9bf0,#7b68ee);color:#fff;
    border-radius:50px;padding:.15rem .6rem;font-size:.7rem;font-weight:600;
    display:inline-block;margin-bottom:.4rem}
  .card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);
    border-radius:16px;padding:1.2rem;margin-bottom:.8rem}
  .preview-box{background:#fff;border-radius:12px;padding:0;overflow:hidden;
    box-shadow:0 8px 32px rgba(0,0,0,.4);position:sticky;top:1rem}
  .preview-label{background:linear-gradient(135deg,#1d9bf0,#7b68ee);color:#fff;
    font-size:.7rem;font-weight:700;padding:.35rem .8rem;letter-spacing:1px;
    text-align:center;text-transform:uppercase}
  .fmt-section{background:rgba(167,139,250,.06);border:1px solid rgba(167,139,250,.2);
    border-radius:14px;padding:1rem 1.2rem;margin-top:.8rem}
  .fmt-section-title{font-size:.8rem;font-weight:700;color:#c4b5fd;
    letter-spacing:.5px;text-transform:uppercase;margin-bottom:.6rem;
    display:flex;align-items:center;gap:.4rem}
  .fmt-field-label{font-size:.72rem;font-weight:600;color:#a78bfa;
    padding:.3rem 0 .2rem;border-top:1px solid rgba(167,139,250,.15);margin-top:.3rem}
  .live-badge{background:rgba(52,211,153,.15);border:1px solid rgba(52,211,153,.4);
    color:#34d399;border-radius:50px;padding:.1rem .5rem;font-size:.6rem;
    font-weight:700;letter-spacing:.5px;margin-left:.4rem}
  .custom-section-card{background:rgba(248,205,218,.05);
    border:1px solid rgba(248,205,218,.2);border-radius:12px;
    padding:.9rem;margin-bottom:.7rem}
  .stButton>button{background:linear-gradient(135deg,#1d9bf0,#7b68ee)!important;
    color:white!important;border:none!important;border-radius:50px!important;
    padding:.45rem 1.5rem!important;font-weight:600!important;
    font-family:'DM Sans',sans-serif!important;transition:all .3s!important}
  .stButton>button:hover{transform:translateY(-1px)!important}
  .stDownloadButton>button{background:linear-gradient(135deg,#f8cdda,#ff6b9d)!important;
    color:#1a1a2e!important;border:none!important;border-radius:50px!important;
    padding:.55rem 1.8rem!important;font-weight:700!important;font-size:.95rem!important}
  .stTextInput>div>div>input,.stTextArea>div>div>textarea,.stSelectbox>div>div{
    background:rgba(255,255,255,.07)!important;
    border:1px solid rgba(255,255,255,.15)!important;
    border-radius:10px!important;color:#e8e6f0!important}
  [data-testid="stSidebar"]{background:rgba(15,12,41,.95)!important;
    border-right:1px solid rgba(255,255,255,.1)}
  label,.stMarkdown p{color:#c8c6e0!important}
  .stProgress>div>div{background:linear-gradient(90deg,#1d9bf0,#f8cdda)!important;
    border-radius:10px!important}
  .streamlit-expanderHeader{background:rgba(255,255,255,.05)!important;
    border-radius:10px!important;color:#e8e6f0!important}
  hr{border-color:rgba(255,255,255,.1)!important}
  .stTabs [data-baseweb="tab-list"]{background:rgba(255,255,255,.05)!important;
    border-radius:12px!important;padding:4px!important}
  .stTabs [data-baseweb="tab"]{color:#aaa8c9!important;border-radius:10px!important}
  .stTabs [aria-selected="true"]{background:rgba(29,155,240,.3)!important;color:white!important}
  .stNumberInput>div>div>input{background:rgba(255,255,255,.07)!important;
    border:1px solid rgba(255,255,255,.15)!important;
    color:#e8e6f0!important;border-radius:10px!important}
  .stColorPicker>div{border-radius:10px!important}
  .stRadio>div{gap:.5rem!important}
  .footer{text-align:center;color:#666;font-size:.72rem;padding:.8rem 0;margin-top:1.5rem}
</style>
""", unsafe_allow_html=True)

# ─── CONSTANTS ─────────────────────────────────────────────────────────────────
FONT_FAMILIES = [
    "Arial","Times New Roman","Georgia","Garamond",
    "Calibri","Cambria","Helvetica","Palatino","Courier New","Trebuchet MS",
]
ALIGNMENTS  = ["Left","Center","Right","Justify"]
LINE_SPACES = ["1.0","1.15","1.5","2.0"]
DEFAULT_FMT = {
    "font_family":"Arial","font_size":10,"bold":False,"italic":False,
    "underline":False,"color":"#000000","highlight":"#ffff00",
    "use_highlight":False,"alignment":"Left","line_spacing":"1.15",
}

# ─── SESSION STATE ─────────────────────────────────────────────────────────────
def init_state():
    for k,v in {
        "step":0,"template":None,"resume_data":{},
        "text_formats":{},"output_format":"DOCX",
        "resume_count":0,"custom_sections":[],
    }.items():
        if k not in st.session_state:
            st.session_state[k] = v
init_state()

# ─── TEMPLATES ─────────────────────────────────────────────────────────────────
TEMPLATES = {
    "Classic Professional":{"icon":"🏛️","desc":"Timeless serif. Corporate & finance.",
        "color":"#1a3a5c","accent":"#c9a227","header_bg":"#1a3a5c","header_text":"#ffffff",
        "font":"Times New Roman","style":"classic","tag":"Corporate"},
    "Modern Minimalist":{"icon":"⬛","desc":"Clean lines. Tech & startups.",
        "color":"#212121","accent":"#00bcd4","header_bg":"#f5f5f5","header_text":"#212121",
        "font":"Helvetica","style":"modern","tag":"Tech"},
    "Creative Edge":{"icon":"🎨","desc":"Bold accent. Design & media.",
        "color":"#4a148c","accent":"#ff6f00","header_bg":"#4a148c","header_text":"#ffffff",
        "font":"Calibri","style":"creative","tag":"Design"},
    "Executive Elite":{"icon":"👔","desc":"Elegant serif, double rule. C-suite.",
        "color":"#1b2a3b","accent":"#8b0000","header_bg":"#ffffff","header_text":"#1b2a3b",
        "font":"Georgia","style":"executive","tag":"Leadership"},
    "Tech ATS-Ready":{"icon":"💻","desc":"ATS-optimised. Engineering.",
        "color":"#0d1117","accent":"#58a6ff","header_bg":"#0d1117","header_text":"#ffffff",
        "font":"Arial","style":"tech","tag":"Engineering"},
    "Navy Gold Prestige":{"icon":"⚓","desc":"Deep navy + gold. Banking & law.",
        "color":"#0a1628","accent":"#d4a843","header_bg":"#0a1628","header_text":"#d4a843",
        "font":"Georgia","style":"navy_gold","tag":"Finance"},
    "Rose Gold Elegance":{"icon":"🌸","desc":"Soft rose palette. Fashion & PR.",
        "color":"#5c3d4a","accent":"#c9847c","header_bg":"#f5e6e0","header_text":"#5c3d4a",
        "font":"Calibri","style":"rose_gold","tag":"Fashion/PR"},
    "Midnight Dark":{"icon":"🌙","desc":"Dramatic dark header. Startups.",
        "color":"#1a1a2e","accent":"#e94560","header_bg":"#16213e","header_text":"#ffffff",
        "font":"Helvetica","style":"midnight","tag":"Startups"},
    "Academic Scholar":{"icon":"🎓","desc":"Publication-ready. Academia.",
        "color":"#2c3e50","accent":"#1a6b3c","header_bg":"#ffffff","header_text":"#2c3e50",
        "font":"Times New Roman","style":"academic","tag":"Research"},
    "Healthcare Pro":{"icon":"🩺","desc":"Clinical style. Medical roles.",
        "color":"#004d5b","accent":"#00897b","header_bg":"#e8f5f3","header_text":"#004d5b",
        "font":"Helvetica","style":"healthcare","tag":"Medical"},
    "Startup Maverick":{"icon":"🚀","desc":"Ultra-bold name, vivid violet.",
        "color":"#0f172a","accent":"#7c3aed","header_bg":"#0f172a","header_text":"#ffffff",
        "font":"Helvetica","style":"startup","tag":"Innovation"},
    "Legal & Law":{"icon":"⚖️","desc":"Formal & structured. Law.",
        "color":"#1c1c2e","accent":"#6b5b2a","header_bg":"#f8f4ec","header_text":"#1c1c2e",
        "font":"Times New Roman","style":"legal","tag":"Law"},
}

# ─── SECTIONS ──────────────────────────────────────────────────────────────────
SECTIONS = [
    {"id":"personal","title":"👤 Personal Information","fields":[
        ("full_name","Full Name","text","e.g. Mansi Sharma"),
        ("job_title","Target Role / Professional Title","text","e.g. Senior Software Engineer"),
        ("email","Email","text","mansi@email.com"),
        ("phone","Phone","text","+91 98765 43210"),
        ("location","City, Country","text","Mumbai, India"),
        ("linkedin","LinkedIn URL","text","linkedin.com/in/mansi"),
        ("portfolio","Portfolio / Website (optional)","text","mansi.dev"),
    ],"ai_prompt":"Write a compelling professional title and LinkedIn headline for a [role] with [X years] experience in [industry]."},
    {"id":"summary","title":"📝 Professional Summary","fields":[
        ("summary","Professional Summary (3–5 sentences)","textarea","A results-driven professional with X years..."),
    ],"ai_prompt":"Write a powerful 4-sentence professional summary for a [role] with [X] years of experience. Focus on impact and value."},
    {"id":"experience","title":"💼 Work Experience","fields":[
        ("exp_company_1","Company #1","text","Google"),
        ("exp_role_1","Job Title #1","text","Senior Engineer"),
        ("exp_dates_1","Dates #1","text","Jan 2021 – Present"),
        ("exp_bullets_1","Achievements #1 (one per line)","textarea","Led migration to microservices reducing latency by 40%\nManaged team of 8 engineers"),
        ("exp_company_2","Company #2 (optional)","text",""),
        ("exp_role_2","Job Title #2 (optional)","text",""),
        ("exp_dates_2","Dates #2 (optional)","text",""),
        ("exp_bullets_2","Achievements #2 (optional)","textarea",""),
        ("exp_company_3","Company #3 (optional)","text",""),
        ("exp_role_3","Job Title #3 (optional)","text",""),
        ("exp_dates_3","Dates #3 (optional)","text",""),
        ("exp_bullets_3","Achievements #3 (optional)","textarea",""),
    ],"ai_prompt":"Write 4 powerful bullet points for a [job title] at [company]. Start with action verbs and include quantified results."},
    {"id":"education","title":"🎓 Education","fields":[
        ("edu_degree_1","Degree #1","text","B.Tech Computer Science"),
        ("edu_school_1","Institution #1","text","IIT Bombay"),
        ("edu_year_1","Year(s) #1","text","2015 – 2019"),
        ("edu_gpa_1","GPA / Grade #1 (optional)","text","9.1 / 10"),
        ("edu_degree_2","Degree #2 (optional)","text",""),
        ("edu_school_2","Institution #2 (optional)","text",""),
        ("edu_year_2","Year(s) #2 (optional)","text",""),
    ],"ai_prompt":"What are the best ways to present education for a [background] applying to [role]?"},
    {"id":"skills","title":"⚡ Skills","fields":[
        ("technical_skills","Technical Skills (comma separated)","textarea","Python, JavaScript, React, AWS, Docker"),
        ("soft_skills","Soft Skills (comma separated)","textarea","Leadership, Communication, Agile"),
        ("languages","Languages","text","English – Native, Hindi – Fluent"),
        ("tools","Tools & Platforms (optional)","textarea","Jira, Git, Figma, Tableau"),
    ],"ai_prompt":"What are the top 10 technical and soft skills for a [role] in [industry] that ATS systems look for in 2025?"},
    {"id":"projects","title":"🚀 Projects (optional)","fields":[
        ("proj_name_1","Project Name #1","text","AI-Powered Chatbot"),
        ("proj_desc_1","Description #1","textarea","Built an NLP chatbot using GPT-4 and FastAPI serving 50k+ users"),
        ("proj_link_1","Link #1 (optional)","text","github.com/mansi/chatbot"),
        ("proj_name_2","Project Name #2 (optional)","text",""),
        ("proj_desc_2","Description #2 (optional)","textarea",""),
        ("proj_link_2","Link #2 (optional)","text",""),
    ],"ai_prompt":"How should I describe a [project type] on my resume? What technical aspects and impact should I emphasise?"},
    {"id":"certifications","title":"🏆 Certifications & Awards (optional)","fields":[
        ("certs","Certifications (one per line)","textarea","AWS Certified Solutions Architect – 2023\nGoogle Professional Data Engineer – 2022"),
        ("awards","Awards (one per line, optional)","textarea","Employee of the Year – 2023\nHackathon Winner – HackIndia 2021"),
    ],"ai_prompt":"Which certifications are most valuable for a [role] in [industry] in 2025?"},
]

TOTAL_STEPS = len(SECTIONS) + 3  # welcome + template + sections + custom + download

# ─── HELPERS ───────────────────────────────────────────────────────────────────
def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2],16) for i in (0,2,4))

def get_fmt(fid):
    return st.session_state.text_formats.get(fid, dict(DEFAULT_FMT))

def save_fmt(fid, fmt):
    st.session_state.text_formats[fid] = fmt

DOCX_FONT_MAP = {
    "Arial":"Arial","Times New Roman":"Times New Roman","Georgia":"Georgia",
    "Garamond":"Garamond","Calibri":"Calibri","Cambria":"Cambria",
    "Helvetica":"Arial","Palatino":"Palatino Linotype",
    "Courier New":"Courier New","Trebuchet MS":"Trebuchet MS",
}
RL_FONT_MAP = {
    "Arial":"Helvetica","Times New Roman":"Times-Roman","Georgia":"Times-Roman",
    "Garamond":"Times-Roman","Calibri":"Helvetica","Cambria":"Times-Roman",
    "Helvetica":"Helvetica","Palatino":"Times-Roman",
    "Courier New":"Courier","Trebuchet MS":"Helvetica",
}

def alignment_docx(a):
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    return {"Left":WD_ALIGN_PARAGRAPH.LEFT,"Center":WD_ALIGN_PARAGRAPH.CENTER,
            "Right":WD_ALIGN_PARAGRAPH.RIGHT,"Justify":WD_ALIGN_PARAGRAPH.JUSTIFY}.get(a,WD_ALIGN_PARAGRAPH.LEFT)

def alignment_rl(a):
    from reportlab.lib.enums import TA_LEFT,TA_CENTER,TA_RIGHT,TA_JUSTIFY
    return {"Left":TA_LEFT,"Center":TA_CENTER,"Right":TA_RIGHT,"Justify":TA_JUSTIFY}.get(a,TA_LEFT)

# ─── LIVE PREVIEW HTML BUILDER ─────────────────────────────────────────────────
def build_preview_html(data: dict, template_name: str, fmts: dict, custom_sections: list) -> str:
    if not template_name:
        return """<div style="font-family:Arial;padding:2rem;color:#888;text-align:center;font-size:.8rem">
            <div style="font-size:2rem;margin-bottom:.5rem">📄</div>
            Choose a template and start filling your details<br>to see your live resume preview here.
        </div>"""

    tm   = TEMPLATES[template_name]
    acc  = tm["accent"]
    hbg  = tm["header_bg"]
    htxt = tm["header_text"]
    font = tm["font"]
    style_id = tm["style"]

    def e(t):  # HTML escape
        return str(t).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

    def fmt_style(fid, default_size=10):
        f   = fmts.get(fid, {})
        ff  = f.get("font_family", font)
        sz  = f.get("font_size", default_size)
        col = f.get("color","#000000")
        bw  = "bold"   if f.get("bold")      else "normal"
        fs  = "italic" if f.get("italic")    else "normal"
        td  = "underline" if f.get("underline") else "none"
        bg  = f"background:{f['highlight']};" if f.get("use_highlight") else ""
        al  = f.get("alignment","Left").lower()
        return f"font-family:'{ff}';font-size:{sz}pt;color:{col};font-weight:{bw};font-style:{fs};text-decoration:{td};{bg}text-align:{al};"

    # Heading style for sections
    def sec_heading_style():
        if style_id in ("classic","navy_gold","tech","midnight","startup","creative"):
            return f"font-family:'{font}';font-size:9pt;font-weight:bold;color:{acc};text-transform:uppercase;letter-spacing:1.5px;margin-top:10px;margin-bottom:2px;border-bottom:1px solid {acc};padding-bottom:2px;"
        elif style_id in ("modern","healthcare","rose_gold"):
            return f"font-family:'{font}';font-size:9.5pt;font-weight:bold;color:#333;text-transform:uppercase;letter-spacing:1px;margin-top:10px;margin-bottom:0;border-bottom:2.5px solid {acc};padding-bottom:2px;"
        elif style_id in ("executive","legal"):
            return f"font-family:'{font}';font-size:9pt;font-weight:bold;color:{acc};text-transform:uppercase;letter-spacing:1.5px;margin-top:10px;margin-bottom:2px;border-bottom:0.5px solid {acc};padding-bottom:1px;"
        else:  # academic
            return f"font-family:'{font}';font-size:9.5pt;font-weight:bold;color:#333;margin-top:10px;margin-bottom:2px;border-bottom:1px solid {acc};padding-bottom:2px;"

    def body_line_style(fid, default=9):
        f   = fmts.get(fid,{})
        sz  = f.get("font_size", default)
        col = f.get("color","#333")
        bw  = "bold"   if f.get("bold")   else "normal"
        fs  = "italic" if f.get("italic") else "normal"
        td  = "underline" if f.get("underline") else "none"
        ff  = f.get("font_family", font)
        bg  = f"background:{f['highlight']};" if f.get("use_highlight") else ""
        return f"font-family:'{ff}';font-size:{sz}pt;color:{col};font-weight:{bw};font-style:{fs};text-decoration:{td};{bg}"

    html = []

    # ── Wrapper ────────────────────────────────────────────────────────────────
    html.append(f"""<div style="font-family:'{font}';background:#fff;padding:0;font-size:9pt;line-height:1.4;color:#222">""")

    # ── Header ─────────────────────────────────────────────────────────────────
    name = e(data.get("full_name","Your Name"))
    job  = e(data.get("job_title",""))
    contacts = " &nbsp;|&nbsp; ".join(filter(None,[
        e(data.get("email","")), e(data.get("phone","")),
        e(data.get("location","")), e(data.get("linkedin","")),
        e(data.get("portfolio",""))
    ]))

    name_fmt = fmts.get("full_name",{})
    name_sz  = name_fmt.get("font_size", 18)
    name_col = name_fmt.get("color", htxt)

    if style_id in ("modern","healthcare","rose_gold"):
        # Left-aligned large name
        html.append(f"""
        <div style="padding:14px 16px 8px;border-bottom:3px solid {acc}">
          <div style="font-family:'{font}';font-size:{name_sz}pt;font-weight:bold;color:{tm['color']};letter-spacing:.5px">{name.upper()}</div>
          <div style="font-size:10pt;color:{acc};margin-top:2px">{job}</div>
          <div style="font-size:7.5pt;color:#777;margin-top:3px">{contacts}</div>
        </div>""")
    elif style_id in ("executive","legal"):
        # Centred with double rule
        html.append(f"""
        <div style="padding:12px 16px 8px;text-align:center;border-top:1.5px solid {acc};border-bottom:0.5px solid {acc}">
          <div style="font-family:'{font}';font-size:{name_sz}pt;font-weight:bold;color:{tm['color']};letter-spacing:1px">{name.upper()}</div>
          <div style="font-size:10pt;color:{acc};font-style:italic;margin-top:2px">{job}</div>
          <div style="font-size:7.5pt;color:#666;margin-top:3px">{contacts}</div>
        </div>""")
    elif style_id == "academic":
        # Centred plain
        html.append(f"""
        <div style="padding:12px 16px 6px;text-align:center">
          <div style="font-family:'{font}';font-size:{name_sz}pt;font-weight:bold;color:{tm['color']}">{name.upper()}</div>
          <div style="font-size:9.5pt;color:{acc};font-style:italic;margin-top:2px">{job}</div>
          <div style="font-size:7.5pt;color:#666;margin-top:3px">{contacts}</div>
          <div style="border-bottom:1px solid {acc};margin-top:6px"></div>
        </div>""")
    else:
        # Coloured header block
        accent_bar = f"border-bottom:4px solid {acc};" if style_id in ("startup","midnight","creative") else ""
        html.append(f"""
        <div style="background:{hbg};padding:14px 16px 10px;{accent_bar}">
          <div style="font-family:'{font}';font-size:{name_sz}pt;font-weight:bold;color:{name_col};text-align:center;letter-spacing:1px">{name.upper()}</div>
          <div style="font-size:9.5pt;color:{acc};text-align:center;margin-top:2px">{job}</div>
          <div style="font-size:7.5pt;color:{htxt};text-align:center;margin-top:3px;opacity:.85">{contacts}</div>
        </div>""")

    html.append('<div style="padding:6px 16px 14px">')

    sh = sec_heading_style()

    # ── Summary ────────────────────────────────────────────────────────────────
    if data.get("summary"):
        html.append(f'<div style="{sh}">Professional Summary</div>')
        html.append(f'<div style="{body_line_style("summary",9)};margin-top:3px;line-height:1.5">{e(data["summary"])}</div>')

    # ── Experience ─────────────────────────────────────────────────────────────
    has_exp = any(data.get(f"exp_company_{i}") for i in range(1,4))
    if has_exp:
        html.append(f'<div style="{sh}">Work Experience</div>')
        for i in range(1,4):
            co    = data.get(f"exp_company_{i}","")
            role  = data.get(f"exp_role_{i}","")
            dates = data.get(f"exp_dates_{i}","")
            bulls = data.get(f"exp_bullets_{i}","")
            if not co: continue
            html.append(f'<div style="margin-top:5px">')
            html.append(f'<span style="{body_line_style(f"exp_role_{i}",9)};font-weight:bold">{e(role)}</span>')
            html.append(f' &nbsp;<span style="color:{acc};font-size:8.5pt">@ {e(co)}</span>')
            html.append(f' &nbsp;<span style="color:#888;font-size:8pt;font-style:italic">{e(dates)}</span>')
            for b in (bulls or "").split("\n"):
                b = b.strip()
                if b:
                    html.append(f'<div style="{body_line_style(f"exp_bullets_{i}",8.5)};padding-left:12px;margin-top:1px">• {e(b)}</div>')
            html.append("</div>")

    # ── Education ──────────────────────────────────────────────────────────────
    has_edu = any(data.get(f"edu_degree_{i}") for i in range(1,3))
    if has_edu:
        html.append(f'<div style="{sh}">Education</div>')
        for i in range(1,3):
            deg = data.get(f"edu_degree_{i}","")
            if not deg: continue
            sch = data.get(f"edu_school_{i}","")
            yr  = data.get(f"edu_year_{i}","")
            gpa = data.get(f"edu_gpa_{i}","")
            html.append(f'<div style="margin-top:4px">')
            html.append(f'<span style="{body_line_style(f"edu_degree_{i}",9)};font-weight:bold">{e(deg)}</span>')
            html.append(f' &nbsp;<span style="color:#555;font-size:8.5pt">— {e(sch)} | {e(yr)}</span>')
            if gpa:
                html.append(f' &nbsp;<span style="color:#777;font-size:8pt;font-style:italic">| {e(gpa)}</span>')
            html.append("</div>")

    # ── Skills ─────────────────────────────────────────────────────────────────
    has_skills = data.get("technical_skills") or data.get("soft_skills")
    if has_skills:
        html.append(f'<div style="{sh}">Skills</div>')
        for lbl, fid in [("Technical","technical_skills"),("Soft Skills","soft_skills"),
                         ("Tools","tools"),("Languages","languages")]:
            if data.get(fid):
                html.append(f'<div style="{body_line_style(fid,8.5)};margin-top:2px"><b>{lbl}:</b> {e(data[fid])}</div>')

    # ── Projects ───────────────────────────────────────────────────────────────
    if data.get("proj_name_1"):
        html.append(f'<div style="{sh}">Projects</div>')
        for i in range(1,3):
            pn = data.get(f"proj_name_{i}","")
            if not pn: continue
            pd = data.get(f"proj_desc_{i}","")
            pl = data.get(f"proj_link_{i}","")
            html.append(f'<div style="margin-top:4px">')
            html.append(f'<span style="{body_line_style(f"proj_name_{i}",9)};font-weight:bold;color:{acc}">{e(pn)}</span>')
            if pl:
                html.append(f' &nbsp;<span style="font-size:7.5pt;color:#4a80c4">{e(pl)}</span>')
            if pd:
                html.append(f'<div style="{body_line_style(f"proj_desc_{i}",8.5)};padding-left:8px;margin-top:1px">{e(pd)}</div>')
            html.append("</div>")

    # ── Certifications ─────────────────────────────────────────────────────────
    if data.get("certs") or data.get("awards"):
        html.append(f'<div style="{sh}">Certifications & Awards</div>')
        for fid in ["certs","awards"]:
            for line in (data.get(fid,"") or "").split("\n"):
                line = line.strip()
                if line:
                    html.append(f'<div style="{body_line_style(fid,8.5)};padding-left:10px;margin-top:1px">• {e(line)}</div>')

    # ── Custom sections ────────────────────────────────────────────────────────
    for cs in custom_sections:
        if cs.get("title") and cs.get("content"):
            html.append(f'<div style="{sh}">{e(cs["title"])}</div>')
            fid = f"custom_{cs['id']}"
            for line in cs["content"].split("\n"):
                line = line.strip()
                if not line: continue
                bullet = line.startswith(("•","-","*"))
                txt    = ("• " + line.lstrip("-•* ")) if bullet else line
                indent = "padding-left:10px;" if bullet else ""
                html.append(f'<div style="{body_line_style(fid,8.5)};{indent}margin-top:1px">{e(txt)}</div>')

    html.append("</div></div>")  # close padding div + wrapper
    return "".join(html)


# ─── FORMAT TOOLBAR ────────────────────────────────────────────────────────────
def format_toolbar(fid: str, label: str, expanded=False):
    """Full 9-option formatting toolbar for one field."""
    with st.expander(f"**{label}**", expanded=expanded):
        fmt = get_fmt(fid)
        c1, c2 = st.columns([3,1])
        with c1:
            fmt["font_family"] = st.selectbox("Font Family", FONT_FAMILIES,
                index=FONT_FAMILIES.index(fmt.get("font_family","Arial"))
                      if fmt.get("font_family","Arial") in FONT_FAMILIES else 0,
                key=f"ff_{fid}")
        with c2:
            fmt["font_size"] = st.number_input("Size (pt)", 6, 72,
                int(fmt.get("font_size",10)), key=f"fs_{fid}")
        st.markdown("**Style**")
        c3,c4,c5 = st.columns(3)
        with c3: fmt["bold"]      = st.checkbox("B Bold",      fmt.get("bold",False),      key=f"b_{fid}")
        with c4: fmt["italic"]    = st.checkbox("I Italic",    fmt.get("italic",False),    key=f"i_{fid}")
        with c5: fmt["underline"] = st.checkbox("U Underline", fmt.get("underline",False), key=f"u_{fid}")
        st.markdown("**Color**")
        c6,c7,c8 = st.columns(3)
        with c6: fmt["color"] = st.color_picker("Text Color", fmt.get("color","#000000"), key=f"col_{fid}")
        with c7: fmt["use_highlight"] = st.checkbox("Highlight", fmt.get("use_highlight",False), key=f"uhl_{fid}")
        with c8:
            if fmt.get("use_highlight"):
                fmt["highlight"] = st.color_picker("BG Color", fmt.get("highlight","#ffff00"), key=f"hl_{fid}")
            else:
                st.markdown("<small style='color:#555'>Enable highlight →</small>", unsafe_allow_html=True)
        st.markdown("**Layout**")
        c9,c10 = st.columns(2)
        with c9:  fmt["alignment"]    = st.selectbox("Alignment",    ALIGNMENTS,  index=ALIGNMENTS.index(fmt.get("alignment","Left"))    if fmt.get("alignment","Left")    in ALIGNMENTS  else 0, key=f"al_{fid}")
        with c10: fmt["line_spacing"] = st.selectbox("Line Spacing", LINE_SPACES, index=LINE_SPACES.index(fmt.get("line_spacing","1.15")) if fmt.get("line_spacing","1.15") in LINE_SPACES else 1, key=f"ls_{fid}")
        # Live preview strip
        bw = "bold"      if fmt.get("bold")      else "normal"
        fs = "italic"    if fmt.get("italic")    else "normal"
        td = "underline" if fmt.get("underline") else "none"
        bg = f"background:{fmt.get('highlight','#fff')};" if fmt.get("use_highlight") else "background:#fff;"
        preview_css = (f"font-family:'{fmt.get('font_family','Arial')}';font-size:{fmt.get('font_size',10)}pt;"
                       f"color:{fmt.get('color','#000')};font-weight:{bw};font-style:{fs};"
                       f"text-decoration:{td};{bg}text-align:{fmt.get('alignment','left').lower()}")
        st.markdown(
            f"<div style='border:1px solid #ddd;border-radius:6px;padding:.35rem .7rem;margin-top:.3rem'>"
            f"<span style='{preview_css}'>Preview — {label}</span></div>",
            unsafe_allow_html=True)
        save_fmt(fid, fmt)


# ─── PREVIEW PANEL ─────────────────────────────────────────────────────────────
def render_preview_panel(height=600):
    """Render the sticky live preview panel."""
    html = build_preview_html(
        st.session_state.resume_data,
        st.session_state.template,
        st.session_state.text_formats,
        st.session_state.custom_sections,
    )
    st.markdown('<div class="preview-box">', unsafe_allow_html=True)
    st.markdown('<div class="preview-label">👁️ LIVE PREVIEW &nbsp;<span class="live-badge">LIVE</span></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div style="height:{height}px;overflow-y:auto;padding:0">'
        f'<div style="transform:scale(0.78);transform-origin:top left;width:128%;min-height:{int(height*1.28)}px">'
        f'{html}</div></div>',
        unsafe_allow_html=True
    )
    st.markdown('</div>', unsafe_allow_html=True)


# ─── AI SIDEBAR ────────────────────────────────────────────────────────────────
def render_ai_sidebar(prompt: str):
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 🤖 AI Advice Hub")
        st.markdown("<small style='color:#aaa8c9'>Get world-class content for this section.</small>", unsafe_allow_html=True)
        with st.expander("💡 Suggested Prompt", expanded=True):
            st.code(prompt, language=None)
            st.caption("Copy → paste into ChatGPT / Gemini / Claude")
        c1,c2 = st.columns(2)
        with c1: st.link_button("ChatGPT ↗","https://chat.openai.com",use_container_width=True)
        with c2: st.link_button("Gemini ↗","https://gemini.google.com",use_container_width=True)
        st.link_button("Claude ↗","https://claude.ai",use_container_width=True)
        st.markdown("**📥 Paste AI response:**")
        resp = st.text_area("AI response",height=110,
            placeholder="Paste the AI suggestion here then copy into the form →",
            key=f"ai_{st.session_state.step}",label_visibility="collapsed")
        if resp:
            st.success("✅ Ready — copy what you need into the form!")
        st.markdown("---")
        st.caption("*Tip: Tell the AI your industry & years of experience for best results.*")


# ─── WELCOME ───────────────────────────────────────────────────────────────────
def render_welcome():
    st.markdown('<div class="main-title">✨ Pro Mansi\'s Resume Builder</div>', unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;color:#aaa8c9;font-size:.9rem'>Craft a job-winning resume • 12 premium templates • Live preview • AI advice</p>", unsafe_allow_html=True)
    c1,c2,c3 = st.columns([1,2,1])
    with c2:
        st.markdown("""<div class="card" style="text-align:center">
        <h3 style="color:#f8cdda;font-family:'Playfair Display',serif">How It Works</h3>
        <p style="color:#c8c6e0;font-size:.9rem;line-height:2">
          1️⃣ &nbsp;Pick your template (12 premium designs)<br>
          2️⃣ &nbsp;Fill details step-by-step with <b>live preview</b> on the right<br>
          3️⃣ &nbsp;Format each field with <b>9 formatting options</b> in a dedicated panel<br>
          4️⃣ &nbsp;Add <b>unlimited custom sections</b> to your resume<br>
          5️⃣ &nbsp;Get AI advice from ChatGPT / Gemini / Claude<br>
          6️⃣ &nbsp;Download as <b>DOCX</b> or <b>PDF</b> in one click
        </p></div>""", unsafe_allow_html=True)
        if st.button("🚀  Start Building My Resume", use_container_width=True):
            st.session_state.step = 1; st.rerun()


# ─── TEMPLATE SELECTION ────────────────────────────────────────────────────────
def render_template_selection():
    st.markdown('<div class="main-title">✨ Pro Mansi\'s Resume Builder</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-header">Step 1 of {TOTAL_STEPS-1}: Choose Your Premium Template</div>', unsafe_allow_html=True)
    st.progress(1/(TOTAL_STEPS-1))

    for row_start in range(0, len(TEMPLATES), 6):
        row  = list(TEMPLATES.items())[row_start:row_start+6]
        cols = st.columns(len(row))
        for idx,(tname,tm) in enumerate(row):
            with cols[idx]:
                sel  = st.session_state.template == tname
                bdr  = "#f8cdda" if sel else "rgba(255,255,255,.15)"
                bg   = "rgba(248,205,218,.1)" if sel else "rgba(255,255,255,.05)"
                hbg  = tm.get("header_bg",tm["color"]); htxt = tm.get("header_text","#fff")
                acc  = tm["accent"]
                ttxt = "#000" if acc in ["#c9a227","#d4a843","#00bcd4","#00897b"] else "#fff"
                st.markdown(f"""<div style="background:{bg};border:2px solid {bdr};border-radius:13px;
                     padding:.65rem .45rem .5rem;text-align:center;margin-bottom:.35rem;min-height:185px">
                  <div style="background:{hbg};border-radius:7px;padding:.35rem .25rem;margin-bottom:.35rem">
                    <div style="font-size:1.2rem">{tm['icon']}</div>
                    <div style="color:{htxt};font-weight:700;font-size:.62rem;letter-spacing:.5px;margin-top:2px">{tname.upper()}</div>
                    <div style="width:40%;height:2px;background:{acc};margin:3px auto 0;border-radius:2px"></div>
                  </div>
                  <div style="color:#c8c6e0;font-size:.62rem;line-height:1.35;margin-bottom:.3rem">{tm['desc']}</div>
                  <span style="background:{acc};border-radius:4px;padding:1px 6px;font-size:.56rem;
                       font-weight:700;color:{ttxt};letter-spacing:.5px">{tm.get('tag','')}</span>
                </div>""", unsafe_allow_html=True)
                lbl = "✅ Selected" if sel else "Select"
                if st.button(lbl, key=f"tmpl_{tname}", use_container_width=True):
                    st.session_state.template = tname; st.rerun()
        st.markdown("")

    if st.session_state.template:
        tm = TEMPLATES[st.session_state.template]
        st.success(f"✅ **{st.session_state.template}** {tm['icon']} selected — *{tm['desc']}*")
        _,c2 = st.columns([4,1])
        with c2:
            if st.button("Continue →", use_container_width=True):
                st.session_state.step = 2; st.rerun()
    else:
        st.info("👆 Click **Select** under any template, then click **Continue**.")


# ─── SECTION FORM — with side-by-side preview + dedicated formatting area ──────
def render_section_form(section_idx: int):
    section  = SECTIONS[section_idx]
    step_num = section_idx + 2
    total    = TOTAL_STEPS - 1
    progress = step_num / total

    render_ai_sidebar(section["ai_prompt"])

    st.markdown('<div class="main-title">✨ Pro Mansi\'s Resume Builder</div>', unsafe_allow_html=True)
    st.progress(progress)
    st.markdown(f'<span class="step-badge">Step {step_num} of {total}</span>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-header">{section["title"]}</div>', unsafe_allow_html=True)

    data = st.session_state.resume_data

    # ── Two columns: form | preview ────────────────────────────────────────────
    form_col, prev_col = st.columns([55, 45], gap="medium")

    with form_col:
        st.markdown("#### 📝 Fill Your Details")
        for fid, label, ftype, placeholder in section["fields"]:
            current = data.get(fid,"")
            if ftype == "textarea":
                val = st.text_area(label, value=current, placeholder=placeholder,
                                   key=f"inp_{fid}", height=85)
            else:
                val = st.text_input(label, value=current, placeholder=placeholder,
                                    key=f"inp_{fid}")
            data[fid] = val

    with prev_col:
        render_preview_panel(height=520)

    st.session_state.resume_data = data

    # ── Dedicated formatting area ──────────────────────────────────────────────
    st.markdown("---")
    st.markdown(
        '<div class="fmt-section">'
        '<div class="fmt-section-title">🎨 Text Formatting &nbsp;'
        '<span style="font-size:.65rem;color:#aaa8c9;font-weight:400;text-transform:none;letter-spacing:0">'
        '— Expand any field below to set Font, Size, Bold, Italic, Underline, Colour, Highlight, Alignment & Line Spacing'
        '</span></div></div>',
        unsafe_allow_html=True
    )

    # Show fields in a 2-column grid
    fields = section["fields"]
    pairs  = [(fields[i], fields[i+1] if i+1 < len(fields) else None)
              for i in range(0, len(fields), 2)]
    for left_field, right_field in pairs:
        fc1, fc2 = st.columns(2)
        with fc1:
            format_toolbar(left_field[0], left_field[1], expanded=False)
        with fc2:
            if right_field:
                format_toolbar(right_field[0], right_field[1], expanded=False)

    # ── Navigation ────────────────────────────────────────────────────────────
    st.markdown("")
    col_back, col_skip, col_next = st.columns([1,1,2])
    with col_back:
        if st.button("← Back", use_container_width=True):
            st.session_state.step -= 1; st.rerun()
    with col_skip:
        if section_idx >= 4:
            if st.button("Skip →", use_container_width=True):
                st.session_state.step += 1; st.rerun()
    with col_next:
        lbl = "Continue →" if step_num < total - 1 else "Custom Sections →"
        if st.button(lbl, use_container_width=True):
            st.session_state.step += 1; st.rerun()


# ─── CUSTOM SECTIONS MANAGER ───────────────────────────────────────────────────
def render_custom_sections():
    step_num = len(SECTIONS) + 2
    total    = TOTAL_STEPS - 1

    render_ai_sidebar(
        "Suggest additional resume sections (e.g. Volunteer Work, Publications, "
        "Speaking, Hobbies, References) that would strengthen a [your role] resume."
    )

    st.markdown('<div class="main-title">✨ Pro Mansi\'s Resume Builder</div>', unsafe_allow_html=True)
    st.progress(step_num / total)
    st.markdown(f'<span class="step-badge">Step {step_num} of {total}</span>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">➕ Add Custom Sections</div>', unsafe_allow_html=True)

    css = st.session_state.custom_sections

    # Two-column: form + preview
    form_col, prev_col = st.columns([55,45], gap="medium")

    with prev_col:
        render_preview_panel(height=560)

    with form_col:
        st.markdown(
            "<p style='color:#aaa8c9;font-size:.82rem'>Add any extra sections — "
            "<b style='color:#c4b5fd'>Volunteer Work, Publications, Speaking, "
            "Hobbies, Languages, References</b> — or anything custom.</p>",
            unsafe_allow_html=True
        )

        # Quick-add
        suggestions = ["Volunteer Work","Publications","Conferences & Speaking",
                       "Interests & Hobbies","References","Research Experience",
                       "Teaching Experience","Freelance Work","Memberships","Training"]
        existing = {c["title"] for c in css}
        available = [s for s in suggestions if s not in existing]
        if available:
            st.markdown("**Quick-add common sections:**")
            qcols = st.columns(min(3, len(available)))
            for qi, sug in enumerate(available[:9]):
                with qcols[qi % 3]:
                    if st.button(f"+ {sug}", key=f"qs_{qi}", use_container_width=True):
                        import time
                        css.append({"id":str(int(time.time()*1000)+qi),"title":sug,"content":""})
                        st.session_state.custom_sections = css; st.rerun()

        # Add custom
        st.markdown("**Or type your own:**")
        nc1, nc2 = st.columns([3,1])
        with nc1:
            new_t = st.text_input("New section heading", placeholder="e.g. Research Experience",
                                  key="new_cs", label_visibility="collapsed")
        with nc2:
            if st.button("＋ Add", use_container_width=True):
                t = (new_t or "").strip()
                if t:
                    import time
                    css.append({"id":str(int(time.time()*1000)),"title":t,"content":""})
                    st.session_state.custom_sections = css; st.rerun()
                else:
                    st.warning("Enter a heading first.")

        # Edit existing
        if css:
            st.markdown(f"#### ✏️ Your Custom Sections ({len(css)})")
            for idx, cs in enumerate(css):
                fid = f"custom_{cs['id']}"
                st.markdown('<div class="custom-section-card">', unsafe_allow_html=True)
                h1,h2,h3,h4 = st.columns([4,1,1,1])
                with h1:
                    new_t = st.text_input("Title", value=cs["title"],
                        key=f"cst_{cs['id']}", label_visibility="collapsed")
                    css[idx]["title"] = new_t
                with h2:
                    if idx > 0 and st.button("↑", key=f"up_{cs['id']}", use_container_width=True):
                        css[idx-1],css[idx] = css[idx],css[idx-1]
                        st.session_state.custom_sections = css; st.rerun()
                with h3:
                    if idx < len(css)-1 and st.button("↓", key=f"dn_{cs['id']}", use_container_width=True):
                        css[idx+1],css[idx] = css[idx],css[idx+1]
                        st.session_state.custom_sections = css; st.rerun()
                with h4:
                    if st.button("🗑️", key=f"del_{cs['id']}", use_container_width=True):
                        css.pop(idx)
                        st.session_state.custom_sections = css; st.rerun()
                # Content
                content_tab, fmt_tab = st.tabs(["📝 Content","🎨 Format"])
                with content_tab:
                    new_c = st.text_area("Content", value=cs.get("content",""), height=100,
                        placeholder="Write content here.\n• Start lines with • – * for bullet points\nOr write as paragraphs",
                        key=f"csc_{cs['id']}", label_visibility="collapsed")
                    css[idx]["content"] = new_c
                with fmt_tab:
                    format_toolbar(fid, cs["title"], expanded=True)
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.info("📋 No custom sections yet. Use the quick-add buttons or type your own above.")

    st.session_state.custom_sections = css

    st.markdown("")
    cb, cn = st.columns([1,3])
    with cb:
        if st.button("← Back", use_container_width=True):
            st.session_state.step -= 1; st.rerun()
    with cn:
        n = len(css)
        if st.button(f"Continue to Download → ({n} custom section{'s' if n!=1 else ''} added)",
                     use_container_width=True):
            st.session_state.step += 1; st.rerun()


# ─── FORMAT & DOWNLOAD ─────────────────────────────────────────────────────────
def render_format_and_download():
    st.markdown('<div class="main-title">✨ Pro Mansi\'s Resume Builder</div>', unsafe_allow_html=True)
    st.progress(1.0)
    st.markdown('<span class="step-badge">Final Step — Generate & Download</span>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🎉 Your Resume is Ready!</div>', unsafe_allow_html=True)

    # Final preview shown prominently
    left_col, right_col = st.columns([45,55], gap="medium")

    with left_col:
        st.markdown("#### 📄 Choose Format")
        fmt_choice = st.radio("Format",["DOCX (Word)","PDF"],horizontal=True,
                              index=0 if st.session_state.output_format=="DOCX" else 1)
        st.session_state.output_format = "DOCX" if "DOCX" in fmt_choice else "PDF"
        d   = st.session_state.resume_data
        css = st.session_state.custom_sections
        st.markdown(f"""<div class="card">
          <p style="color:#c8c6e0;margin:0;line-height:2.1">
            <b style="color:#f8cdda">Name:</b> {d.get('full_name','—')}<br>
            <b style="color:#f8cdda">Role:</b> {d.get('job_title','—')}<br>
            <b style="color:#f8cdda">Template:</b> {st.session_state.template or '—'}<br>
            <b style="color:#f8cdda">Format:</b> {st.session_state.output_format}<br>
            <b style="color:#f8cdda">Custom Sections:</b> {len(css)}
            {(' — ' + ', '.join(c['title'] for c in css)) if css else ''}
          </p></div>""", unsafe_allow_html=True)
        st.markdown("#### ⚡ Generate & Download")
        gc1, gc2 = st.columns(2)
        with gc1:
            if st.button("🔄 Generate Resume", use_container_width=True):
                with st.spinner("Building your resume…"):
                    try:
                        tmpl = st.session_state.template or list(TEMPLATES.keys())[0]
                        fmts = st.session_state.text_formats
                        rdat = st.session_state.resume_data
                        css  = st.session_state.custom_sections
                        if st.session_state.output_format == "DOCX":
                            fb   = generate_docx(rdat, tmpl, fmts, css)
                            mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                            ext  = "docx"
                        else:
                            fb   = generate_pdf(rdat, tmpl, fmts, css)
                            mime = "application/pdf"
                            ext  = "pdf"
                        st.session_state.generated_file = fb
                        st.session_state.generated_mime = mime
                        st.session_state.generated_ext  = ext
                        st.session_state.resume_count  += 1
                        st.success("✅ Generated!")
                    except Exception as ex:
                        st.error(f"Error: {ex}")
        with gc2:
            if st.session_state.get("generated_file"):
                name = d.get("full_name","Resume").replace(" ","_")
                st.download_button(
                    label=f"⬇️ Download {st.session_state.generated_ext.upper()}",
                    data=st.session_state.generated_file,
                    file_name=f"{name}_Resume.{st.session_state.generated_ext}",
                    mime=st.session_state.generated_mime,
                    use_container_width=True)
        st.markdown("")
        cb, cn = st.columns(2)
        with cb:
            if st.button("← Edit Resume", use_container_width=True):
                st.session_state.step -= 1; st.rerun()
        with cn:
            if st.button("🆕 Build Another", use_container_width=True):
                count = st.session_state.resume_count
                for k in list(st.session_state.keys()): del st.session_state[k]
                init_state()
                st.session_state.resume_count = count; st.rerun()
        if st.session_state.resume_count > 0:
            st.markdown(f"<div class='footer'>✨ {st.session_state.resume_count} resume(s) built today!</div>",
                        unsafe_allow_html=True)

    with right_col:
        st.markdown("#### 👁️ Final Preview")
        render_preview_panel(height=600)


# ─── DOCX GENERATION ───────────────────────────────────────────────────────────
def generate_docx(data, template, fmts, custom_sections):
    from docx import Document
    from docx.shared import Pt, RGBColor, Cm
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc  = Document()
    tmpl = TEMPLATES[template]
    a_rgb = hex_to_rgb(tmpl["accent"])

    for sec in doc.sections:
        sec.top_margin = sec.bottom_margin = Cm(1.8)
        sec.left_margin = sec.right_margin = Cm(2.2)

    def _run(para, text, fid=None, bold_ov=False):
        f  = fmts.get(fid, dict(DEFAULT_FMT)) if fid else dict(DEFAULT_FMT)
        if bold_ov: f = dict(f); f["bold"] = True
        r  = para.add_run(str(text))
        r.font.name  = DOCX_FONT_MAP.get(f.get("font_family","Arial"), tmpl["font"])
        r.font.size  = Pt(f.get("font_size",10))
        r.bold       = f.get("bold",False)
        r.italic     = f.get("italic",False)
        r.underline  = f.get("underline",False)
        rr,gg,bb = hex_to_rgb(f.get("color","#000000"))
        r.font.color.rgb = RGBColor(rr,gg,bb)
        para.alignment = alignment_docx(f.get("alignment","Left"))
        return r

    def add_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after  = Pt(4)
        display = title if tmpl["style"]=="academic" else title.upper()
        r = p.add_run(display)
        r.font.name = tmpl["font"]; r.font.size = Pt(12); r.bold = True
        r.font.color.rgb = RGBColor(*a_rgb)
        bdr = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
        bt.set(qn("w:val"),"single")
        bt.set(qn("w:sz"),"12" if tmpl["style"] in ("modern","healthcare","rose_gold") else "6")
        bt.set(qn("w:space"),"1"); bt.set(qn("w:color"),tmpl["accent"].lstrip("#"))
        bdr.append(bt); p._p.get_or_add_pPr().append(bdr)

    # Header
    hdr_bg  = tmpl.get("header_bg",tmpl["color"]).lstrip("#")
    hdr_txt = hex_to_rgb(f"#{tmpl.get('header_text','#ffffff').lstrip('#')}")
    dark    = tmpl["style"] in ("classic","navy_gold","tech","midnight","startup","creative")

    def shade(para, fill):
        pPr = para._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"),"clear"); shd.set(qn("w:color"),"auto"); shd.set(qn("w:fill"),fill)
        pPr.append(shd)

    from docx.enum.text import WD_ALIGN_PARAGRAPH
    for txt, size, is_title in [(data.get("full_name","Your Name").upper(),22,False),
                                (data.get("job_title",""),13,True)]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if dark: shade(p, hdr_bg)
        r = p.add_run(txt); r.font.name = tmpl["font"]; r.font.size = Pt(size)
        if size == 22: r.bold = True
        if dark: r.font.color.rgb = RGBColor(*hdr_txt) if not is_title else RGBColor(*a_rgb)

    contacts = [data.get(f,"") for f in ["email","phone","location","linkedin","portfolio"] if data.get(f)]
    cp = doc.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if dark: shade(cp, hdr_bg)
    cr = cp.add_run("  |  ".join(contacts)); cr.font.name = tmpl["font"]; cr.font.size = Pt(9)
    if dark: cr.font.color.rgb = RGBColor(*hdr_txt)
    doc.add_paragraph()

    if data.get("summary"):
        add_heading("Professional Summary")
        p = doc.add_paragraph(); _run(p, data["summary"], "summary")

    if any(data.get(f"exp_company_{i}") for i in range(1,4)):
        add_heading("Work Experience")
        for i in range(1,4):
            co = data.get(f"exp_company_{i}","")
            if not co: continue
            p = doc.add_paragraph()
            r1 = p.add_run(data.get(f"exp_role_{i}","")); r1.bold=True; r1.font.size=Pt(11); r1.font.name=tmpl["font"]
            r2 = p.add_run(f"  •  {co}"); r2.font.size=Pt(11); r2.font.name=tmpl["font"]; r2.font.color.rgb=RGBColor(*a_rgb)
            r3 = p.add_run(f"  |  {data.get(f'exp_dates_{i}','')}"); r3.font.size=Pt(10); r3.font.name=tmpl["font"]; r3.font.color.rgb=RGBColor(100,100,100)
            for b in (data.get(f"exp_bullets_{i}","") or "").split("\n"):
                if b.strip():
                    bp = doc.add_paragraph(style="List Bullet"); _run(bp, b.strip(), f"exp_bullets_{i}")
            doc.add_paragraph()

    if any(data.get(f"edu_degree_{i}") for i in range(1,3)):
        add_heading("Education")
        for i in range(1,3):
            deg = data.get(f"edu_degree_{i}","")
            if not deg: continue
            p = doc.add_paragraph()
            r1 = p.add_run(deg); r1.bold=True; r1.font.size=Pt(11); r1.font.name=tmpl["font"]
            r2 = p.add_run(f"  —  {data.get(f'edu_school_{i}','')}  |  {data.get(f'edu_year_{i}','')}"); r2.font.size=Pt(10); r2.font.name=tmpl["font"]
            gpa = data.get(f"edu_gpa_{i}","")
            if gpa: r3 = p.add_run(f"  |  {gpa}"); r3.font.size=Pt(10); r3.italic=True; r3.font.name=tmpl["font"]

    if data.get("technical_skills") or data.get("soft_skills"):
        add_heading("Skills")
        for lbl,fid in [("Technical","technical_skills"),("Soft Skills","soft_skills"),("Tools","tools"),("Languages","languages")]:
            if data.get(fid):
                p = doc.add_paragraph()
                r1 = p.add_run(f"{lbl}:  "); r1.bold=True; r1.font.name=tmpl["font"]; r1.font.size=Pt(10)
                _run(p, data[fid], fid)

    if data.get("proj_name_1"):
        add_heading("Projects")
        for i in range(1,3):
            pn = data.get(f"proj_name_{i}","")
            if not pn: continue
            p = doc.add_paragraph()
            r1 = p.add_run(pn); r1.bold=True; r1.font.size=Pt(11); r1.font.name=tmpl["font"]; r1.font.color.rgb=RGBColor(*a_rgb)
            pl = data.get(f"proj_link_{i}","")
            if pl: r2 = p.add_run(f"  |  {pl}"); r2.font.size=Pt(9); r2.font.name=tmpl["font"]; r2.font.color.rgb=RGBColor(90,120,200)
            pd = data.get(f"proj_desc_{i}","")
            if pd: dp = doc.add_paragraph(); _run(dp, pd, f"proj_desc_{i}")

    if data.get("certs") or data.get("awards"):
        add_heading("Certifications & Awards")
        for fid in ["certs","awards"]:
            for line in (data.get(fid,"") or "").split("\n"):
                if line.strip():
                    bp = doc.add_paragraph(style="List Bullet"); _run(bp, line.strip(), fid)

    for cs in custom_sections:
        if cs.get("title") and cs.get("content"):
            add_heading(cs["title"])
            fid = f"custom_{cs['id']}"
            p = doc.add_paragraph(); _run(p, cs["content"], fid)

    buf = io.BytesIO(); doc.save(buf); return buf.getvalue()


# ─── PDF GENERATION ────────────────────────────────────────────────────────────
def generate_pdf(data, template, fmts, custom_sections):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.colors import HexColor

    tmpl = TEMPLATES[template]; sid = tmpl["style"]
    acc  = HexColor(tmpl["accent"]); hbg = HexColor(tmpl.get("header_bg",tmpl["color"]))
    htxt = HexColor(tmpl.get("header_text","#ffffff"))
    bf   = RL_FONT_MAP.get(tmpl["font"],"Helvetica")
    bfb  = bf+"-Bold"; bfi = bf+("-Oblique" if "Helvetica" in bf or "Courier" in bf else "-Italic")
    lm   = rm = (1.0 if sid in ("executive","legal","academic") else 0.75)*inch
    buf  = io.BytesIO()
    doc  = SimpleDocTemplate(buf,pagesize=letter,leftMargin=lm,rightMargin=rm,
                             topMargin=0.7*inch,bottomMargin=0.7*inch)
    W = letter[0]-lm-rm; story=[]

    def ps(fid,default=10,extra=None):
        f   = {**fmts.get(fid,dict(DEFAULT_FMT)),**(extra or {})}
        fn  = RL_FONT_MAP.get(f.get("font_family","Arial"),bf)
        if f.get("bold") and f.get("italic"): fn += "-BoldOblique" if "Helvetica" in fn or "Courier" in fn else "-BoldItalic"
        elif f.get("bold"):    fn += "-Bold"
        elif f.get("italic"): fn += "-Oblique" if "Helvetica" in fn or "Courier" in fn else "-Italic"
        col = HexColor(f.get("color","#222")); al = alignment_rl(f.get("alignment","Left"))
        sz  = f.get("font_size",default); ls = float(f.get("line_spacing","1.15"))
        kw  = dict(fontName=fn,fontSize=sz,textColor=col,alignment=al,leading=max(sz*ls*1.2,sz+2),spaceAfter=3)
        if f.get("use_highlight"): kw["backColor"] = HexColor(f.get("highlight","#ffff00"))
        return ParagraphStyle(f"p{fid}{default}",**kw)

    def tag(text,fid):
        f = fmts.get(fid,{}); t = str(text)
        if f.get("underline"): t = f"<u>{t}</u>"
        if f.get("italic"):    t = f"<i>{t}</i>"
        if f.get("bold"):      t = f"<b>{t}</b>"
        return t

    def add_sec(title):
        h = title if sid=="academic" else title.upper()
        if sid in ("classic","navy_gold","tech","midnight","startup","creative"):
            story.append(Paragraph(h, ParagraphStyle("sh",fontName=bfb,fontSize=10.5,textColor=acc,spaceBefore=10,spaceAfter=3)))
            story.append(HRFlowable(width=W,thickness=1,color=acc,spaceAfter=4))
        elif sid in ("modern","healthcare","rose_gold"):
            story.append(Paragraph(h, ParagraphStyle("sh",fontName=bfb,fontSize=11,textColor=HexColor(tmpl["color"]),spaceBefore=10,spaceAfter=0)))
            story.append(HRFlowable(width=W,thickness=2,color=acc,spaceAfter=4,spaceBefore=2))
        elif sid in ("executive","legal"):
            story.append(Paragraph(h, ParagraphStyle("sh",fontName=bfb,fontSize=11,textColor=acc,spaceBefore=10,spaceAfter=2)))
            story.append(HRFlowable(width=W,thickness=0.5,color=acc,spaceAfter=4))
        else:
            story.append(Paragraph(h, ParagraphStyle("sh",fontName=bfb,fontSize=11,textColor=HexColor(tmpl["color"]),spaceBefore=10,spaceAfter=2)))
            story.append(HRFlowable(width=W,thickness=1,color=acc,spaceAfter=4))

    nm  = data.get("full_name","Your Name").upper()
    jb  = data.get("job_title","")
    cts = "   |   ".join(filter(None,[data.get(f,"") for f in ["email","phone","location","linkedin","portfolio"]]))
    if sid in ("classic","navy_gold","tech","midnight","startup","creative"):
        ns = ParagraphStyle("nh",fontName=bfb,fontSize=22,textColor=htxt,alignment=TA_CENTER,leading=26)
        js = ParagraphStyle("jh",fontName=bf,fontSize=12,textColor=acc,alignment=TA_CENTER,leading=15,spaceBefore=2)
        cs_s = ParagraphStyle("ct",fontName=bf,fontSize=8,textColor=htxt,alignment=TA_CENTER,spaceBefore=4)
        t = Table([[Paragraph(nm,ns)],[Paragraph(jb,js)],[Paragraph(cts,cs_s)]],colWidths=[W])
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),hbg),("TOPPADDING",(0,0),(-1,0),14),
            ("BOTTOMPADDING",(0,-1),(-1,-1),14),("LEFTPADDING",(0,0),(-1,-1),12),("RIGHTPADDING",(0,0),(-1,-1),12)]))
        if sid in ("startup","midnight","creative"): t.setStyle(TableStyle([("LINEBELOW",(0,-1),(-1,-1),4,acc)]))
        story.append(t); story.append(Spacer(1,8))
    elif sid in ("modern","healthcare","rose_gold"):
        for s,c,sz in [(nm,HexColor(tmpl["color"]),26),(jb,acc,12),(cts,HexColor("#666"),8.5)]:
            story.append(Paragraph(s, ParagraphStyle(f"hh{sz}",fontName=bfb if sz==26 else bf,fontSize=sz,textColor=c,alignment=TA_LEFT,leading=max(sz*1.3,sz+3),spaceBefore=2)))
        story.append(HRFlowable(width=W,thickness=3,color=acc,spaceAfter=8,spaceBefore=4))
    elif sid in ("executive","legal"):
        story += [HRFlowable(width=W,thickness=1,color=acc,spaceAfter=4),
            Paragraph(nm,ParagraphStyle("nh",fontName=bfb,fontSize=20,textColor=HexColor(tmpl["color"]),alignment=TA_CENTER,leading=24,spaceAfter=2)),
            Paragraph(jb,ParagraphStyle("jh",fontName=bfi,fontSize=12,textColor=acc,alignment=TA_CENTER,leading=15)),
            Paragraph(cts,ParagraphStyle("ct",fontName=bf,fontSize=8.5,textColor=HexColor("#555"),alignment=TA_CENTER,spaceBefore=4)),
            HRFlowable(width=W,thickness=1,color=acc,spaceAfter=2,spaceBefore=4),
            HRFlowable(width=W,thickness=0.4,color=acc,spaceAfter=8)]
    else:
        story += [Paragraph(nm,ParagraphStyle("nh",fontName=bfb,fontSize=18,textColor=HexColor(tmpl["color"]),alignment=TA_CENTER,spaceAfter=2)),
            Paragraph(jb,ParagraphStyle("jh",fontName=bfi,fontSize=11,textColor=acc,alignment=TA_CENTER,spaceAfter=3)),
            Paragraph(cts,ParagraphStyle("ct",fontName=bf,fontSize=8.5,textColor=HexColor("#555"),alignment=TA_CENTER)),
            HRFlowable(width=W,thickness=1,color=acc,spaceAfter=8,spaceBefore=6)]

    bs = ParagraphStyle("b",fontName=bf,fontSize=10,textColor=HexColor("#222"),spaceAfter=3,leading=14)

    if data.get("summary"):
        add_sec("Professional Summary")
        story.append(Paragraph(tag(data["summary"],"summary"), ps("summary",10)))

    if any(data.get(f"exp_company_{i}") for i in range(1,4)):
        add_sec("Work Experience")
        for i in range(1,4):
            co = data.get(f"exp_company_{i}","")
            if not co: continue
            story.append(Paragraph(
                f'<b>{data.get(f"exp_role_{i}","")}</b>  <font color="{tmpl["accent"]}">{co}</font>  <font size="9" color="#888">{data.get(f"exp_dates_{i}","")}</font>',bs))
            for b in (data.get(f"exp_bullets_{i}","") or "").split("\n"):
                if b.strip(): story.append(Paragraph(f"• {tag(b.strip(),f'exp_bullets_{i}')}",ps(f"exp_bullets_{i}",10,{"leftIndent":14})))
            story.append(Spacer(1,4))

    if any(data.get(f"edu_degree_{i}") for i in range(1,3)):
        add_sec("Education")
        for i in range(1,3):
            deg = data.get(f"edu_degree_{i}","")
            if not deg: continue
            line = f'<b>{deg}</b>  —  {data.get(f"edu_school_{i}","")}  |  {data.get(f"edu_year_{i}","")}'
            if data.get(f"edu_gpa_{i}"): line += f'  |  <i>{data[f"edu_gpa_{i}"]}</i>'
            story.append(Paragraph(line,bs))

    if data.get("technical_skills") or data.get("soft_skills"):
        add_sec("Skills")
        for lbl,fid in [("Technical","technical_skills"),("Soft Skills","soft_skills"),("Tools","tools"),("Languages","languages")]:
            if data.get(fid): story.append(Paragraph(f"<b>{lbl}:</b>  {tag(data[fid],fid)}",ps(fid,10)))

    if data.get("proj_name_1"):
        add_sec("Projects")
        for i in range(1,3):
            pn = data.get(f"proj_name_{i}","")
            if not pn: continue
            line = f'<font color="{tmpl["accent"]}"><b>{pn}</b></font>'
            if data.get(f"proj_link_{i}"): line += f'  |  <font size="9" color="#4a80c4">{data[f"proj_link_{i}"]}</font>'
            story.append(Paragraph(line,bs))
            if data.get(f"proj_desc_{i}"): story.append(Paragraph(tag(data[f"proj_desc_{i}"],f"proj_desc_{i}"),ps(f"proj_desc_{i}",10,{"leftIndent":12})))

    if data.get("certs") or data.get("awards"):
        add_sec("Certifications & Awards")
        for fid in ["certs","awards"]:
            for line in (data.get(fid,"") or "").split("\n"):
                if line.strip(): story.append(Paragraph(f"• {tag(line.strip(),fid)}",ps(fid,10,{"leftIndent":14})))

    for cs in custom_sections:
        if cs.get("title") and cs.get("content"):
            add_sec(cs["title"])
            fid = f"custom_{cs['id']}"
            for line in cs["content"].split("\n"):
                if not line.strip(): continue
                bullet = line.strip().startswith(("•","-","*"))
                txt = ("• " + line.strip().lstrip("-•* ")) if bullet else line.strip()
                story.append(Paragraph(tag(txt,fid),ps(fid,10,{"leftIndent":14 if bullet else 0})))

    doc.build(story); return buf.getvalue()


# ─── SIDEBAR NAV ───────────────────────────────────────────────────────────────
def render_sidebar_nav():
    with st.sidebar:
        st.markdown("### 🗺️ Navigation")
        names = (["🏠 Welcome","🖼️ Template"]
                 + [s["title"] for s in SECTIONS]
                 + ["➕ Custom Sections","⬇️ Download"])
        for i, sname in enumerate(names):
            if i == st.session_state.step:
                st.markdown(f"**→ {sname}**")
            elif i < st.session_state.step:
                if st.button(f"✓ {sname}", key=f"nav_{i}", use_container_width=True):
                    st.session_state.step = i; st.rerun()
            else:
                st.markdown(f"<span style='color:#555'>{sname}</span>", unsafe_allow_html=True)


# ─── MAIN ROUTER ───────────────────────────────────────────────────────────────
render_sidebar_nav()
step = st.session_state.step
custom_step = len(SECTIONS) + 2

if   step == 0: render_welcome()
elif step == 1: render_template_selection()
elif 2 <= step <= len(SECTIONS)+1: render_section_form(step-2)
elif step == custom_step: render_custom_sections()
else: render_format_and_download()
