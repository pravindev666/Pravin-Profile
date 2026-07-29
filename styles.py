# styles.py - Dignified Professional Design System with Native Night View & Large Typography

def get_custom_css(dark_mode=False):
    if dark_mode:
        bg_primary = "#0F172A"
        bg_card = "#1E293B"
        accent_primary = "#94A3B8"
        accent_secondary = "#CBD5E1"
        accent_warm = "#E2C07A"
        accent_highlight = "#60A5FA"
        accent_success = "#4ADE80"
        text_primary = "#F8FAFC"
        text_secondary = "#CBD5E1"
        text_muted = "#94A3B8"
        border_light = "#334155"
        shadow_card = "0 8px 30px rgba(0, 0, 0, 0.4)"
        shadow_hover = "0 14px 40px rgba(96, 165, 250, 0.2)"
        hero_quote_bg = "rgba(226, 192, 122, 0.08)"
        nav_bg = "rgba(15, 23, 42, 0.92)"
        chip_bg = "rgba(148, 163, 184, 0.1)"
        chip_border = "rgba(148, 163, 184, 0.25)"
    else:
        bg_primary = "#FAFAFA"
        bg_card = "#FFFFFF"
        accent_primary = "#1F3A5F"
        accent_secondary = "#4A6B82"
        accent_warm = "#C8963E"
        accent_highlight = "#2563EB"
        accent_success = "#2E7D32"
        text_primary = "#1F2937"
        text_secondary = "#4B5563"
        text_muted = "#6B7280"
        border_light = "#E5E7EB"
        shadow_card = "0 4px 20px rgba(31, 58, 95, 0.05)"
        shadow_hover = "0 10px 30px rgba(31, 58, 95, 0.12)"
        hero_quote_bg = "rgba(31, 58, 95, 0.04)"
        nav_bg = "rgba(250, 250, 250, 0.92)"
        chip_bg = "rgba(31, 58, 95, 0.06)"
        chip_border = "rgba(31, 58, 95, 0.15)"

    return f"""
<style>
/* ============================================================
   GOOGLE FONTS
   ============================================================ */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400;1,600&display=swap');

/* ============================================================
   DYNAMIC CSS DESIGN TOKENS
   ============================================================ */
:root {{
    --bg-primary: {bg_primary};
    --bg-card: {bg_card};
    --accent-primary: {accent_primary};
    --accent-secondary: {accent_secondary};
    --accent-warm: {accent_warm};
    --accent-highlight: {accent_highlight};
    --accent-success: {accent_success};
    --text-primary: {text_primary};
    --text-secondary: {text_secondary};
    --text-muted: {text_muted};
    --border-light: {border_light};
    --shadow-card: {shadow_card};
    --shadow-hover: {shadow_hover};
    --hero-quote-bg: {hero_quote_bg};
    --nav-bg: {nav_bg};
    --chip-bg: {chip_bg};
    --chip-border: {chip_border};
    --radius-card: 18px;
    --radius-pill: 50px;
    --font-sans: 'Inter', -apple-system, sans-serif;
    --font-serif: 'Playfair Display', Georgia, serif;
}}

/* ============================================================
   STREAMLIT CHROME REMOVAL
   ============================================================ */
#MainMenu, header, footer, .stDeployButton, 
div[data-testid="stToolbar"], 
div[data-testid="stDecoration"], 
div[data-testid="stStatusWidget"] {{
    display: none !important;
}}

/* ============================================================
   GLOBAL BASE STYLES
   ============================================================ */
html {{
    scroll-behavior: smooth;
}}

.stApp {{
    background-color: var(--bg-primary) !important;
    font-family: var(--font-sans) !important;
    color: var(--text-primary) !important;
    transition: background-color 300ms ease, color 300ms ease;
}}

.main .block-container {{
    max-width: 1120px !important;
    padding: 0 28px 80px 28px !important;
    margin: 0 auto !important;
}}

/* Streamlit Toggle Container Styling */
div[data-testid="stCheckbox"] label span p,
div[data-testid="stWidgetLabel"] p {{
    font-size: 16px !important;
    font-weight: 700 !important;
    color: var(--text-primary) !important;
}}

/* ============================================================
   SCROLL PROGRESS BAR
   ============================================================ */
.scroll-progress {{
    position: fixed;
    top: 0;
    left: 0;
    width: 0%;
    height: 4px;
    background: linear-gradient(90deg, #1F3A5F, #C8963E, #2563EB);
    z-index: 10000;
    transition: width 100ms linear;
}}

/* ============================================================
   STICKY NAVIGATION BAR
   ============================================================ */
.sticky-nav {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 9999;
    background: var(--nav-bg);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-bottom: 1px solid var(--border-light);
    padding: 0 32px;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 300ms ease;
}}

.nav-inner {{
    max-width: 1120px;
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: space-between;
}}

.nav-logo {{
    display: flex;
    align-items: center;
    gap: 12px;
}}

.nav-initials {{
    width: 38px;
    height: 38px;
    border-radius: 12px;
    background: linear-gradient(135deg, #1F3A5F, #4A6B82);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 15px;
    letter-spacing: 0.5px;
}}

.nav-name {{
    font-weight: 700;
    font-size: 18px;
    color: var(--text-primary);
}}

.nav-links {{
    display: flex;
    gap: 8px;
    align-items: center;
}}

.nav-links a {{
    text-decoration: none;
    color: var(--text-secondary);
    font-size: 15px;
    font-weight: 600;
    padding: 8px 16px;
    border-radius: var(--radius-pill);
    transition: all 200ms ease;
}}

.nav-links a:hover {{
    color: var(--accent-primary);
    background: var(--chip-bg);
}}

/* ============================================================
   SECTION HEADERS (LARGE FONTS)
   ============================================================ */
.section-block {{
    margin-top: 48px;
    animation: fadeInUp 600ms ease both;
}}

.section-label {{
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--accent-secondary);
    margin-bottom: 8px;
}}

.section-title {{
    font-family: var(--font-serif);
    font-size: 38px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 10px;
    line-height: 1.25;
}}

.section-subtitle {{
    font-size: 18px;
    color: var(--text-secondary);
    line-height: 1.7;
    max-width: 720px;
}}

/* ============================================================
   HERO SECTION
   ============================================================ */
.hero-container {{
    display: flex;
    align-items: center;
    gap: 40px;
    padding-top: 80px;
}}

.hero-photo-wrapper {{
    flex: 0 0 360px;
}}

.hero-photo {{
    width: 360px;
    height: 440px;
    object-fit: cover;
    object-position: center top;
    border-radius: 24px;
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.15);
    border: 4px solid var(--bg-card);
    transition: transform 300ms ease, box-shadow 300ms ease;
}}

.hero-photo:hover {{
    transform: scale(1.02);
    box-shadow: var(--shadow-hover);
}}

.hero-name {{
    font-family: var(--font-serif);
    font-size: 52px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 6px;
    line-height: 1.1;
}}

.hero-role {{
    font-size: 20px;
    font-weight: 600;
    color: var(--accent-secondary);
    margin-bottom: 6px;
}}

.hero-location {{
    font-size: 16px;
    color: var(--text-secondary);
    margin-bottom: 16px;
    font-weight: 500;
}}

.hero-meta-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px 24px;
    margin-bottom: 16px;
}}

.hero-meta-label {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--text-muted);
    margin-bottom: 3px;
}}

.hero-meta-value {{
    font-size: 18px;
    font-weight: 600;
    color: var(--text-primary);
}}

.hero-quote {{
    font-family: var(--font-serif);
    font-size: 18px;
    font-style: italic;
    color: var(--accent-primary);
    line-height: 1.65;
    margin: 16px 0;
    padding: 14px 18px;
    background: var(--hero-quote-bg);
    border-left: 4px solid var(--accent-warm);
    border-radius: 0 12px 12px 0;
}}

/* ============================================================
   BADGES & CHIPS
   ============================================================ */
.badges-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 12px;
}}

.badge-pill {{
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 9px 20px;
    border-radius: var(--radius-pill);
    font-size: 15px;
    font-weight: 600;
    transition: all 200ms ease;
}}

.badge-green {{
    background: rgba(46, 125, 50, 0.12);
    color: var(--accent-success);
    border: 1px solid rgba(46, 125, 50, 0.25);
}}

.badge-blue {{
    background: var(--chip-bg);
    color: var(--accent-primary);
    border: 1px solid var(--chip-border);
}}

.badge-gold {{
    background: rgba(200, 150, 62, 0.12);
    color: var(--accent-warm);
    border: 1px solid rgba(200, 150, 62, 0.25);
}}

/* ============================================================
   CARDS & GRIDS
   ============================================================ */
.profile-card-static {{
    background: var(--bg-card);
    border-radius: var(--radius-card);
    border: 1px solid var(--border-light);
    padding: 28px;
    box-shadow: var(--shadow-card);
    transition: all 300ms ease;
}}

.profile-card-static:hover {{
    box-shadow: var(--shadow-hover);
    transform: translateY(-3px);
}}

.glance-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin-top: 20px;
}}

.glance-item {{
    background: var(--bg-card);
    border-radius: 14px;
    border: 1px solid var(--border-light);
    padding: 18px;
    text-align: center;
    box-shadow: var(--shadow-card);
    transition: all 250ms ease;
}}

.glance-item:hover {{
    transform: translateY(-4px);
    border-color: var(--accent-secondary);
    box-shadow: var(--shadow-hover);
}}

.glance-icon {{
    font-size: 30px;
    margin-bottom: 10px;
}}

.glance-label {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-muted);
    margin-bottom: 6px;
}}

.glance-value {{
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.4;
}}

/* ============================================================
   FAMILY & COMPATIBILITY GRIDS
   ============================================================ */
.family-grid, .compat-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin-top: 20px;
}}

.family-card, .compat-col {{
    background: var(--bg-card);
    border-radius: var(--radius-card);
    border: 1px solid var(--border-light);
    padding: 28px;
    box-shadow: var(--shadow-card);
    transition: all 300ms ease;
}}

.family-card:hover, .compat-col:hover {{
    transform: translateY(-4px);
    box-shadow: var(--shadow-hover);
}}

.family-icon {{
    font-size: 36px;
    margin-bottom: 10px;
}}

.family-name {{
    font-size: 22px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 4px;
}}

.family-role {{
    font-size: 15px;
    font-weight: 600;
    color: var(--accent-secondary);
    margin-bottom: 14px;
}}

.family-value-chip {{
    display: inline-flex;
    padding: 7px 18px;
    border-radius: var(--radius-pill);
    font-size: 14px;
    font-weight: 600;
    background: var(--chip-bg);
    color: var(--accent-primary);
    border: 1px solid var(--chip-border);
    margin: 4px 4px 4px 0;
}}

.compat-col-title {{
    font-size: 15px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.8px;
    margin-bottom: 20px;
    padding-bottom: 12px;
    border-bottom: 2px solid var(--border-light);
}}

.compat-col-title.mine {{
    color: var(--accent-primary);
    border-bottom-color: var(--accent-primary);
}}

.compat-col-title.looking {{
    color: var(--accent-warm);
    border-bottom-color: var(--accent-warm);
}}

.compat-item {{
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 12px 0;
    font-size: 17px;
    color: var(--text-primary);
    line-height: 1.6;
}}

.compat-check {{
    color: var(--accent-success);
    font-weight: 800;
    font-size: 18px;
}}

/* ============================================================
   TIMELINE
   ============================================================ */
.timeline-container {{
    position: relative;
    padding-left: 36px;
    margin-top: 16px;
}}

.timeline-container::before {{
    content: '';
    position: absolute;
    left: 14px;
    top: 8px;
    bottom: 8px;
    width: 3px;
    background: linear-gradient(to bottom, #1F3A5F, #4A6B82, #C8963E);
    border-radius: 3px;
}}

.timeline-item {{
    position: relative;
    padding-bottom: 24px;
}}

.timeline-item:last-child {{
    padding-bottom: 0;
}}

.timeline-dot {{
    position: absolute;
    left: -33px;
    top: 4px;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: var(--bg-card);
    border: 4px solid var(--accent-primary);
    box-shadow: 0 0 0 4px rgba(31, 58, 95, 0.12);
    transition: all 300ms ease;
}}

.timeline-item:hover .timeline-dot {{
    transform: scale(1.3);
    border-color: var(--accent-warm);
}}

.timeline-year {{
    font-size: 13px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: var(--accent-secondary);
    margin-bottom: 6px;
}}

.timeline-title {{
    font-size: 19px;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 6px;
}}

.timeline-desc {{
    font-size: 16px;
    color: var(--text-secondary);
    line-height: 1.7;
}}

/* ============================================================
   WHAT MAKES ME HAPPY & LITTLE THINGS
   ============================================================ */
.happy-grid, .little-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-top: 16px;
}}

.happy-item, .little-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-light);
    border-radius: 14px;
    padding: 16px;
    text-align: center;
    font-size: 15px;
    font-weight: 600;
    color: var(--text-primary);
    box-shadow: var(--shadow-card);
    transition: all 250ms ease;
}}

.happy-item:hover, .little-card:hover {{
    transform: translateY(-4px);
    border-color: var(--accent-secondary);
    box-shadow: var(--shadow-hover);
}}

.little-label {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: var(--text-muted);
    margin-bottom: 6px;
}}

.little-value {{
    font-size: 17px;
    font-weight: 700;
    color: var(--text-primary);
}}

/* ============================================================
   QUOTE CARDS
   ============================================================ */
.quote-card {{
    background: var(--bg-card);
    border: 1px solid var(--border-light);
    border-radius: 20px;
    padding: 32px;
    text-align: center;
    margin: 20px 0;
    box-shadow: var(--shadow-card);
}}

.quote-text {{
    font-family: var(--font-serif);
    font-size: 23px;
    font-style: italic;
    color: var(--accent-primary);
    line-height: 1.75;
    max-width: 760px;
    margin: 0 auto;
}}

/* ============================================================
   FOOTER & BACK TO TOP
   ============================================================ */
.footer-section {{
    text-align: center;
    padding: 48px 0 36px;
    margin-top: 48px;
    border-top: 1px solid var(--border-light);
}}

.footer-thanks {{
    font-family: var(--font-serif);
    font-size: 26px;
    color: var(--text-primary);
    margin-bottom: 10px;
}}

.footer-wish {{
    font-size: 17px;
    color: var(--text-secondary);
    margin-bottom: 24px;
}}

.footer-privacy {{
    font-size: 13px;
    color: var(--text-muted);
    max-width: 540px;
    margin: 0 auto;
    line-height: 1.6;
}}

.back-to-top {{
    position: fixed;
    bottom: 36px;
    right: 36px;
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: var(--accent-primary);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 20px;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.2);
    cursor: pointer;
    transition: all 250ms ease;
    z-index: 999;
    text-decoration: none;
}}

.back-to-top:hover {{
    transform: translateY(-4px) scale(1.08);
}}

/* ============================================================
   RESPONSIVE DESIGN
   ============================================================ */
@media (max-width: 900px) {{
    .hero-container {{ flex-direction: column; text-align: center; gap: 32px; }}
    .hero-photo-wrapper {{ flex: none; }}
    .hero-photo {{ width: 300px; height: 380px; }}
    .glance-grid {{ grid-template-columns: repeat(2, 1fr); }}
    .family-grid, .compat-grid {{ grid-template-columns: 1fr; }}
    .nav-links {{ display: none; }}
    .hero-name {{ font-size: 40px; }}
    .section-title {{ font-size: 30px; }}
}}

@media (max-width: 600px) {{
    .main .block-container {{ padding: 0 16px 50px 16px !important; }}
    .hero-photo {{ width: 260px; height: 320px; }}
    .glance-grid, .happy-grid, .little-grid {{ grid-template-columns: 1fr 1fr; }}
    .profile-card-static {{ padding: 24px; }}
}}

/* Streamlit expanders */
div[data-testid="stExpander"] summary {{
    font-size: 17px !important;
    font-weight: 700 !important;
    color: var(--text-primary) !important;
}}

div[data-testid="stExpander"] div[data-testid="stExpanderDetails"] {{
    font-size: 16px !important;
    color: var(--text-secondary) !important;
    line-height: 1.8 !important;
}}
</style>
"""


def get_scroll_js():
    """JavaScript for scroll progress and smooth anchor scroll."""
    return """
<script>
document.addEventListener('DOMContentLoaded', function() {
    window.addEventListener('scroll', function() {
        const progressBar = document.getElementById('scrollProgress');
        if (progressBar) {
            const scrollTop = window.scrollY;
            const docHeight = document.documentElement.scrollHeight - window.innerHeight;
            const scrollPercent = (scrollTop / docHeight) * 100;
            progressBar.style.width = scrollPercent + '%';
        }
    });
});
</script>
"""
