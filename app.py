# app.py - Pravin A Mathew Matrimonial Profile - Streamlit Application
import streamlit as st
import base64
import os
from data import PROFILE
from styles import get_custom_css, get_scroll_js

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Pravin A Mathew — Matrimonial Profile",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject SEO and Open Graph meta tags
seo_html = f"""
<title>Pravin A Mathew – Matrimonial Profile</title>
<meta name=\"description\" content=\"Discover Pravin A Mathew's profile: a strategic INTJ builder, entrepreneur, and loving partner seeking meaningful connection.\" />
<link rel=\"canonical\" href=\"https://pravinmathew.streamlit.app/\" />
<meta property=\"og:title\" content=\"Pravin A Mathew – Matrimonial Profile\" />
<meta property=\"og:description\" content=\"Strategic builder, entrepreneur, and INTJ personality. Explore his values, dreams, and how he envisions a shared future.\" />
<meta property=\"og:type\" content=\"website\" />
<meta property=\"og:url\" content=\"https://pravinmathew.streamlit.app/\" />
<meta property=\"og:image\" content=\"https://pravinmathew.streamlit.app/assets/pravin_photo.jpg\" />
<meta name=\"twitter:card\" content=\"summary_large_image\" />
<meta name=\"twitter:title\" content=\"Pravin A Mathew – Matrimonial Profile\" />
<meta name=\"twitter:description\" content=\"Strategic builder, entrepreneur, and INTJ personality looking for a meaningful partnership.\" />
<meta name=\"twitter:image\" content=\"https://pravinmathew.streamlit.app/assets/pravin_photo.jpg\" />
"""
st.markdown(seo_html, unsafe_allow_html=True)



def html(content):
    st.markdown(content, unsafe_allow_html=True)


def get_image_base64(image_path):
    abs_path = os.path.join(os.path.dirname(__file__), image_path)
    if os.path.exists(abs_path):
        with open(abs_path, "rb") as f:
            data = base64.b64encode(f.read()).decode()
        ext = image_path.split('.')[-1].lower()
        mime = f"image/{'jpeg' if ext in ('jpg','jpeg') else ext}"
        return f"data:{mime};base64,{data}"
    return ""


# ─────────────────────────────────────────────────────────────
# NIGHT VIEW TOGGLE (Sidebar — no gap in main content)
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Display Settings")
    dark_mode = st.toggle("🌙 Night View", value=False, key="night_mode")

# ─────────────────────────────────────────────────────────────
# INJECT STYLES & SCRIPTS
# ─────────────────────────────────────────────────────────────
html(get_custom_css(dark_mode))
html(get_scroll_js())


# ─────────────────────────────────────────────────────────────
# SCROLL PROGRESS & STICKY NAVBAR
# ─────────────────────────────────────────────────────────────
def render_navbar():
    html('<div class="scroll-progress" id="scrollProgress"></div>')
    html(
'<div class="sticky-nav">'
'<div class="nav-inner">'
'<div class="nav-logo">'
'<div class="nav-initials">PM</div>'
'<span class="nav-name">Pravin A Mathew</span>'
'</div>'
'<div class="nav-links">'
'<a href="#about">About</a>'
'<a href="#purpose">Purpose</a>'
'<a href="#profession">Profession</a>'
'<a href="#values">Values</a>'
'<a href="#family">Family</a>'
'<a href="#contact">Contact</a>'
'</div>'
'</div>'
'</div>'
    )


# ─────────────────────────────────────────────────────────────
# HERO SECTION
# ─────────────────────────────────────────────────────────────
def render_hero():
    p = PROFILE
    img_b64 = get_image_base64(p["photo_path"])

    badge_styles = ["badge-green", "badge-green", "badge-blue", "badge-gold", "badge-blue", "badge-green"]
    badges_html = ""
    for i, badge in enumerate(p["badges"]):
        style = badge_styles[i] if i < len(badge_styles) else "badge-blue"
        badges_html += f'<span class="badge-pill {style}">{badge}</span>'

    meta_items = [
        ("Age", f'{p["age"]} Years'),
        ("Height", p["height"]),
        ("Religion", p["religion"]),
        ("Languages", ", ".join(p["languages"])),
        ("Education", p["education_summary"]),
        ("Income", p["salary"]),
    ]
    meta_html = ""
    for label, value in meta_items:
        meta_html += (
            '<div class="hero-meta-item">'
            f'<span class="hero-meta-label">{label}</span>'
            f'<span class="hero-meta-value">{value}</span>'
            '</div>'
        )

    html(
        '<div class="hero-container" id="hero">'
        '<div class="hero-photo-wrapper">'
        f'<img src="{img_b64}" class="hero-photo" alt="Pravin A Mathew" />'
        '</div>'
        '<div class="hero-details">'
        f'<div class="hero-name">{p["name"]}</div>'
        f'<div class="hero-role">{p["role"]}</div>'
        f'<div class="hero-location">📍 {p["location"]} &nbsp;·&nbsp; {p["company"]}</div>'
        f'<div class="hero-meta-grid">{meta_html}</div>'
        f'<div class="hero-quote">"{p["hero_quote"]}"</div>'
        f'<div class="badges-row">{badges_html}</div>'
        '</div>'
        '</div>'
    )


# ─────────────────────────────────────────────────────────────
# PROFILE AT A GLANCE
# ─────────────────────────────────────────────────────────────
def render_glance():
    p = PROFILE
    glance_data = [
        ("🎂", "Age & Height", p["quick_summary"]["Age & Height"]),
        ("📍", "Location", p["quick_summary"]["Location"]),
        ("🛠️", "Profession", p["quick_summary"]["Profession"]),
        ("🎓", "Education", p["quick_summary"]["Education"]),
        ("💰", "Annual Income", p["quick_summary"]["Annual Income"]),
        ("✝️", "Religion", p["quick_summary"]["Religion"]),
        ("🗣️", "Languages", p["quick_summary"]["Languages"]),
        ("🌿", "Lifestyle", p["quick_summary"]["Lifestyle"]),
    ]
    items_html = ""
    for icon, label, value in glance_data:
        items_html += (
            '<div class="glance-item">'
            f'<div class="glance-icon">{icon}</div>'
            f'<div class="glance-label">{label}</div>'
            f'<div class="glance-value">{value}</div>'
            '</div>'
        )

    html(
        '<div class="section-block" id="about">'
        '<div class="section-label">Profile at a Glance</div>'
        '<div class="section-title">Know Me in 30 Seconds</div>'
        '<div class="section-subtitle">Key profile parameters for prospective brides and families.</div>'
        f'<div class="glance-grid">{items_html}</div>'
        '</div>'
    )


def render_about():
    p = PROFILE
    html(
        '<div class="section-block">'
        '<div class="section-label">About Me</div>'
        '<div class="section-title">An INTJ Mindset — Strategic, Calm &amp; Dependable</div>'
        '<div class="profile-card-static" style="margin-top:20px;">'
        f'<p style="font-size:18px;line-height:1.85;color:var(--text-primary);margin-bottom:16px;">{p["about_me"]}</p>'
        f'<p style="font-size:17px;line-height:1.85;color:var(--text-secondary);font-style:italic;">{p["introvert_reflection"]}</p>'
        '</div>'
        '</div>'
    )


def render_core_purpose():
    p = PROFILE
    cp = p["core_purpose"]
    html(
        '<div class="section-block" id="purpose">'
        '<div class="section-label">Core Purpose</div>'
        f'<div class="section-title">{cp["title"]}</div>'
        '<div class="quote-card" style="margin-top:20px;text-align:left;padding:36px;">'
        f'<div style="font-size:18px;line-height:1.8;color:var(--text-primary);">{cp["body"]}</div>'
        '</div>'
        '</div>'
    )


def render_beyond_work():
    p = PROFILE
    bw = p["beyond_work"]
    topics_html = "".join([f'<span class="family-value-chip" style="font-size:14px;padding:7px 16px;">{t}</span>' for t in bw["continuous_learning"]["topics"]])

    html(
        '<div class="section-block">'
        '<div class="section-label">Mindset</div>'
        '<div class="section-title">Beyond My Daily Job</div>'
        '<div class="section-subtitle">System architecture is my profession, but analytical thinking and intellectual growth define my life.</div>'
        '<div class="family-grid" style="margin-top:20px;">'
        '<div class="family-card">'
        '<div class="family-icon">⚙️</div>'
        f'<div class="family-name">{bw["builder_mindset"]["title"]}</div>'
        f'<div style="font-size:15px;line-height:1.7;color:var(--text-secondary);margin-top:8px;">{bw["builder_mindset"]["description"]}</div>'
        '</div>'
        '<div class="family-card">'
        '<div class="family-icon">📈</div>'
        f'<div class="family-name">{bw["entrepreneurship"]["title"]}</div>'
        f'<div style="font-size:15px;line-height:1.7;color:var(--text-secondary);margin-top:8px;">{bw["entrepreneurship"]["description"]}</div>'
        '</div>'
        '</div>'
        '<div class="profile-card-static" style="margin-top:16px;">'
        '<div style="font-size:17px;font-weight:700;color:var(--text-primary);margin-bottom:10px;">📚 Intellectual Pursuits</div>'
        '<div style="font-size:15px;color:var(--text-secondary);margin-bottom:12px;">Topics I enjoy studying and analyzing:</div>'
        f'<div>{topics_html}</div>'
        '</div>'
        '</div>'
    )


def render_professional_foundation():
    p = PROFILE
    pf = p["professional_foundation"]
    comp_html = "".join([f'<div class="compat-item"><span class="compat-check">✓</span> {c}</div>' for c in pf["core_competencies"]])
    traj_html = "".join([f'<div class="compat-item"><span class="compat-check">🚀</span> {t}</div>' for t in pf["career_trajectory"]])

    html(
        '<div class="section-block" id="profession">'
        '<div class="section-label">Profession</div>'
        '<div class="section-title">Professional Foundation</div>'
        '<div class="profile-card-static" style="margin-top:20px;margin-bottom:16px;">'
        '<div class="hero-meta-label">Current Role</div>'
        f'<div style="font-size:17px;font-weight:700;color:var(--accent-primary);margin-top:4px;">{pf["current_role"]}</div>'
        '</div>'
        '<div class="compat-grid">'
        '<div class="compat-col">'
        '<div class="compat-col-title mine">Core Competencies</div>'
        f'{comp_html}'
        '</div>'
        '<div class="compat-col">'
        '<div class="compat-col-title looking">Long-Term Trajectory</div>'
        f'{traj_html}'
        '</div>'
        '</div>'
        '</div>'
    )


def render_personality():
    p = PROFILE
    categories_html = ""
    for cat_name, traits in p["personality"].items():
        chips = "".join([f'<span class="family-value-chip" style="font-size:14px;padding:7px 18px;">{t}</span>' for t in traits])
        categories_html += (
            '<div style="margin-bottom:20px;">'
            f'<div style="font-size:14px;font-weight:700;text-transform:uppercase;letter-spacing:1.5px;color:var(--accent-secondary);margin-bottom:10px;">{cat_name}</div>'
            f'<div>{chips}</div>'
            '</div>'
        )

    html(
        '<div class="section-block">'
        '<div class="section-label">Character</div>'
        '<div class="section-title">Personality Traits</div>'
        f'<div class="profile-card-static" style="margin-top:20px;">{categories_html}</div>'
        '</div>'
    )


def render_friends_describe():
    p = PROFILE
    chips_html = "".join([f'<span class="badge-pill badge-blue" style="font-size:15px;padding:9px 20px;">💬 {desc}</span>' for desc in p["friends_describe"]])
    html(
        '<div class="section-block">'
        '<div class="section-label">Social Validation</div>'
        '<div class="section-title">Friends &amp; Colleagues Describe Me As</div>'
        f'<div class="badges-row" style="margin-top:16px;">{chips_html}</div>'
        '</div>'
    )


def render_life_priorities():
    p = PROFILE
    items_html = ""
    for pri in p["life_priorities"]:
        filled = "★" * pri["rating"]
        empty = "☆" * (5 - pri["rating"])
        items_html += (
            '<div style="display:flex;align-items:center;justify-content:space-between;padding:14px 0;border-bottom:1px solid var(--border-light);">'
            '<div>'
            f'<div style="font-size:17px;font-weight:700;color:var(--text-primary);">{pri["name"]}</div>'
            f'<div style="font-size:14px;color:var(--text-secondary);margin-top:2px;">{pri["desc"]}</div>'
            '</div>'
            f'<div style="font-size:15px;color:var(--accent-warm);letter-spacing:2px;">{filled}{empty}</div>'
            '</div>'
        )

    html(
        '<div class="section-block" id="values">'
        '<div class="section-label">What I Value</div>'
        '<div class="section-title">Life Priorities</div>'
        f'<div class="profile-card-static" style="margin-top:20px;">{items_html}</div>'
        '</div>'
    )


def render_happy():
    p = PROFILE
    items_html = "".join([f'<div class="happy-item">{item}</div>' for item in p["what_makes_me_happy"]])
    html(
        '<div class="section-block">'
        '<div class="section-label">Simple Joys</div>'
        '<div class="section-title">What Brings Me Joy</div>'
        f'<div class="happy-grid">{items_html}</div>'
        '</div>'
    )


def render_little_things():
    p = PROFILE
    items_html = ""
    for label, value in p["little_things"].items():
        items_html += (
            '<div class="little-card">'
            f'<div class="little-label">{label}</div>'
            f'<div class="little-value">{value}</div>'
            '</div>'
        )
    html(
        '<div class="section-block">'
        '<div class="section-label">Preferences</div>'
        '<div class="section-title">Little Things About Me</div>'
        f'<div class="little-grid">{items_html}</div>'
        '</div>'
    )


def render_communication():
    p = PROFILE
    html(
        '<div class="section-block">'
        '<div class="section-label">Emotional Maturity</div>'
        '<div class="section-title">Communication &amp; Handling Challenges</div>'
        '<div class="profile-card-static" style="margin-top:20px;">'
        '<p style="font-size:16px;line-height:1.8;color:var(--text-primary);margin-bottom:14px;">'
        f'<strong style="color:var(--accent-primary);">Communication:</strong> {p["communication_style"]}'
        '</p>'
        '<p style="font-size:16px;line-height:1.8;color:var(--text-primary);">'
        f'<strong style="color:var(--accent-primary);">Challenges:</strong> {p["how_i_handle_challenges"]}'
        '</p>'
        '</div>'
        '</div>'
    )


def render_compatibility():
    p = PROFILE
    my_items = "".join([f'<div class="compat-item"><span class="compat-check">✓</span> {item}</div>' for item in p["compatibility"]["my_lifestyle"]])
    looking_items = "".join([f'<div class="compat-item"><span class="compat-check">✓</span> {item}</div>' for item in p["compatibility"]["looking_for"]])

    html(
        '<div class="section-block">'
        '<div class="section-label">Compatibility</div>'
        '<div class="section-title">My Lifestyle &amp; What I&#39;m Looking For</div>'
        '<div class="compat-grid">'
        '<div class="compat-col">'
        '<div class="compat-col-title mine">My Lifestyle &amp; Values</div>'
        f'{my_items}'
        '</div>'
        '<div class="compat-col">'
        '<div class="compat-col-title looking">Looking For</div>'
        f'{looking_items}'
        '</div>'
        '</div>'
        '</div>'
    )


def render_expectations():
    p = PROFILE
    exp_items = "".join([f'<div class="compat-item"><span class="compat-check">✓</span> {exp}</div>' for exp in p["marriage_expectations"]])

    html(
        '<div class="section-block">'
        '<div class="section-label">Marriage &amp; Future</div>'
        '<div class="section-title">What I Expect From Marriage</div>'
        f'<div class="profile-card-static" style="margin-top:20px;">{exp_items}</div>'
        '<div style="margin-top:24px;">'
        '<div class="section-label">Financial Prudence</div>'
        '<div class="section-title" style="font-size:26px;">Financial Philosophy</div>'
        '<div class="quote-card" style="margin-top:14px;">'
        f'<div class="quote-text">&ldquo;{p["financial_philosophy"]}&rdquo;</div>'
        '</div>'
        '</div>'
        '</div>'
    )


def render_family():
    p = PROFILE
    fam = p["family"]

    def family_card(icon, member):
        values_html = "".join([f'<span class="family-value-chip">{v}</span>' for v in member["values"]])
        return (
            '<div class="family-card">'
            f'<div class="family-icon">{icon}</div>'
            f'<div class="family-name">{member["name"]}</div>'
            f'<div class="family-role">{member["role"]}</div>'
            '<div class="glance-label">Known For</div>'
            f'<div>{values_html}</div>'
            '</div>'
        )

    html(
        '<div class="section-block" id="family">'
        '<div class="section-label">Family</div>'
        '<div class="section-title">My Family</div>'
        f'<div class="section-subtitle">{fam["values_summary"]}</div>'
        '<div class="family-grid">'
        f'{family_card("👨", fam["father"])}'
        f'{family_card("👩", fam["mother"])}'
        '</div>'
        '</div>'
    )


def render_future_roadmap():
    p = PROFILE
    items_html = ""
    for item in p["future_roadmap"]:
        items_html += (
            '<div class="timeline-item">'
            '<div class="timeline-dot"></div>'
            f'<div class="timeline-year">{item["icon"]} {item["title"]}</div>'
            f'<div class="timeline-desc">{item["desc"]}</div>'
            '</div>'
        )

    html(
        '<div class="section-block">'
        '<div class="section-label">Life Journey</div>'
        '<div class="section-title">Future Roadmap</div>'
        '<div class="profile-card-static" style="margin-top:20px;">'
        f'<div class="timeline-container">{items_html}</div>'
        '</div>'
        '</div>'
    )


def render_faq():
    p = PROFILE
    html(
        '<div class="section-block">'
        '<div class="section-label">Questions</div>'
        '<div class="section-title">Frequently Asked Questions</div>'
        '</div>'
    )
    for faq in p["faqs"]:
        with st.expander(faq["q"]):
            st.write(faq["a"])


def render_contact():
    p = PROFILE
    c = p["contact"]
    html(
        '<div class="section-block" id="contact">'
        '<div class="quote-card" style="padding:40px;">'
        '<div style="font-family:var(--font-serif);font-size:30px;font-weight:700;color:var(--accent-primary);margin-bottom:10px;">Interested? Let&#39;s Connect</div>'
        '<div style="font-size:17px;color:var(--text-secondary);margin-bottom:24px;line-height:1.7;">'
        'If you feel we might be a good match, please feel free to reach out through family or directly.'
        '</div>'
        f'<div style="font-size:18px;font-weight:700;color:var(--text-primary);margin-bottom:12px;">📍 {c["location"]}</div>'
        f'<div style="font-size:18px;font-weight:700;color:var(--accent-primary);margin-bottom:8px;">👨 <a href="tel:{c["father_phone"].replace(" ","")}" style="color:inherit;text-decoration:none;">{c["father_name"]}: {c["father_phone"]}</a></div>'
        f'<div style="font-size:18px;font-weight:700;color:var(--accent-primary);">📱 <a href="tel:{c["self_phone"].replace(" ","")}" style="color:inherit;text-decoration:none;">{c["self_name"]}: {c["self_phone"]}</a></div>'
        '</div>'
        '</div>'
    )


def render_footer():
    p = PROFILE
    html(
        '<div class="footer-section">'
        '<div class="footer-thanks">Thank you for taking the time to review my profile.</div>'
        '<div class="footer-wish">I wish you and your family happiness, health, and peace. 🙏</div>'
        f'<div class="footer-privacy">{p["contact"]["respect_note"]}</div>'
        '</div>'
    )


def render_back_to_top():
    html('<a href="#hero" class="back-to-top" title="Back to top">↑</a>')


# ─────────────────────────────────────────────────────────────
# MAIN APPLICATION
# ─────────────────────────────────────────────────────────────
def main():
    render_navbar()
    render_hero()
    render_glance()
    render_about()
    render_core_purpose()
    render_beyond_work()
    render_professional_foundation()
    render_life_priorities()
    render_personality()
    render_friends_describe()
    render_happy()
    render_little_things()
    render_communication()
    render_compatibility()
    render_expectations()
    render_family()
    render_future_roadmap()
    render_faq()
    render_contact()
    render_footer()
    render_back_to_top()


if __name__ == "__main__":
    main()
