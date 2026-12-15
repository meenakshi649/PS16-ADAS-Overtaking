
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pathlib import Path


# -------------------------------------------------
# PROJECT PATHS
# -------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

CHART_DIR = PROJECT_DIR / "Test_Results"
OUTPUT_DIR = PROJECT_DIR / "PPT"

OUTPUT_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "PS16_ADAS_Highway_Overtaking.pptx"


# -------------------------------------------------
# PRESENTATION SETTINGS
# -------------------------------------------------

prs = Presentation()

prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BG = RGBColor(13, 25, 43)
PANEL = RGBColor(25, 43, 65)
ACCENT = RGBColor(0, 180, 216)
WHITE = RGBColor(245, 248, 252)
GREY = RGBColor(185, 198, 212)
GREEN = RGBColor(55, 190, 130)
ORANGE = RGBColor(245, 166, 35)
RED = RGBColor(225, 75, 75)


# -------------------------------------------------
# HELPER FUNCTIONS
# -------------------------------------------------

def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BG
    shape.line.fill.background()


def add_text(slide, text, x, y, w, h,
             size=20, color=WHITE, bold=False,
             align=PP_ALIGN.LEFT):

    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    tf = box.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.alignment = align

    run = p.add_run()
    run.text = str(text)
    run.font.name = "Aptos"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color

    return box


def add_title(slide, title, number):

    add_text(
        slide, title,
        0.55, 0.3, 12, 0.65,
        28, ACCENT, True
    )

    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.55), Inches(1.05),
        Inches(12.2), Inches(0.025)
    )

    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()

    add_text(
        slide,
        f"PS16 | ADAS HIGHWAY OVERTAKING                         {number:02d} / 10",
        0.55, 7.12, 12, 0.2,
        9, GREY
    )


def new_slide(title, number):

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_background(slide)
    add_title(slide, title, number)

    return slide


def add_bullet_list(slide, items, x, y, w,
                    size=19, gap=0.72):

    for i, item in enumerate(items):

        add_text(
            slide,
            "• " + item,
            x, y + i * gap,
            w, 0.6,
            size, WHITE
        )


def add_card(slide, heading, description,
             x, y, w, h, color=ACCENT):

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y),
        Inches(w), Inches(h)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL
    shape.line.color.rgb = color

    add_text(
        slide, heading,
        x + 0.12, y + 0.12,
        w - 0.24, 0.45,
        16, color, True,
        PP_ALIGN.CENTER
    )

    add_text(
        slide, description,
        x + 0.15, y + 0.65,
        w - 0.3, h - 0.75,
        12, WHITE,
        False,
        PP_ALIGN.CENTER
    )


def add_chart(slide, filename, x, y, w, h):

    chart_path = CHART_DIR / filename

    if chart_path.exists():

        slide.shapes.add_picture(
            str(chart_path),
            Inches(x), Inches(y),
            width=Inches(w),
            height=Inches(h)
        )

    else:

        add_text(
            slide,
            f"Chart not found: {filename}",
            x, y, w, h,
            14, ORANGE
        )


# -------------------------------------------------
# SLIDE 1 - TITLE
# -------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

add_text(
    slide,
    "ADVANCED DRIVER ASSISTANCE SYSTEM",
    0.8, 1.4, 11.8, 0.6,
    20, ACCENT, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "REAL-TIME ADAS FOR SAFE\nHIGHWAY OVERTAKING",
    0.8, 2.2, 11.8, 1.6,
    34, WHITE, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "Under Restricted Visibility and Sensor Uncertainty",
    1, 4.0, 11.3, 0.6,
    20, GREY, False,
    PP_ALIGN.CENTER
)

add_card(
    slide,
    "PROJECT TYPE",
    "Simulation-Based ADAS Software Prototype",
    3.7, 5.2, 5.9, 1.0
)

add_text(
    slide,
    "PS16 | WHY YZ INTERNSHIP 2026",
    2, 6.8, 9.3, 0.3,
    12, ACCENT, True,
    PP_ALIGN.CENTER
)


# -------------------------------------------------
# SLIDE 2 - PROBLEM STATEMENT
# -------------------------------------------------

slide = new_slide("PROBLEM STATEMENT", 2)

add_bullet_list(
    slide,
    [
        "Highway overtaking becomes difficult under fog, rain and low-light conditions.",
        "Sensor uncertainty and occlusion can reduce the reliability of vehicle detection.",
        "Drivers may struggle to estimate obstacle distance and collision risk.",
        "Unsafe overtaking decisions can create dangerous road situations.",
        "A decision-support system is needed to analyse conditions and generate explainable warnings."
    ],
    0.9, 1.5, 11.5,
    19, 0.95
)


# -------------------------------------------------
# SLIDE 3 - OBJECTIVES
# -------------------------------------------------

slide = new_slide("PROJECT OBJECTIVES", 3)

objectives = [
    ("01", "Scenario Simulation",
     "Generate different highway traffic and visibility conditions."),

    ("02", "Sensor Detection",
     "Simulate camera and radar confidence and fusion."),

    ("03", "Risk Estimation",
     "Estimate collision risk and time-to-collision."),

    ("04", "Failure Analysis",
     "Model occlusion, uncertainty and sensor failures."),

    ("05", "Decision Support",
     "Generate explainable overtaking recommendations."),

    ("06", "Performance Analysis",
     "Evaluate results through charts and an interactive dashboard.")
]

positions = [
    (0.8, 1.5), (4.65, 1.5), (8.5, 1.5),
    (0.8, 4.0), (4.65, 4.0), (8.5, 4.0)
]

for (num, heading, desc), (x, y) in zip(objectives, positions):

    add_card(
        slide,
        num + " | " + heading,
        desc,
        x, y, 3.4, 1.8
    )


# -------------------------------------------------
# SLIDE 4 - SYSTEM ARCHITECTURE
# -------------------------------------------------

slide = new_slide("PROPOSED SYSTEM ARCHITECTURE", 4)

architecture = [
    ("HIGHWAY SCENARIO\nSIMULATION", 0.8),
    ("VEHICLE & OBSTACLE\nDETECTION", 3.25),
    ("SENSOR FUSION &\nCONFIDENCE", 5.7),
    ("COLLISION RISK\nESTIMATION", 8.15),
    ("OVERTAKING\nDECISION", 10.6)
]

for label, x in architecture:

    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(2.1),
        Inches(1.85), Inches(1.2)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = PANEL
    shape.line.color.rgb = ACCENT

    tf = shape.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER

    r = p.add_run()
    r.text = label
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = WHITE

for x in [2.7, 5.15, 7.6, 10.05]:

    arrow = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT,
        Inches(x), Inches(2.7),
        Inches(x + 0.5), Inches(2.7)
    )

    arrow.line.color.rgb = ACCENT
    arrow.line.width = Pt(2)

add_card(
    slide,
    "SUPPORTING ANALYSIS",
    "Driver warnings | Occlusion | Sensor failure | Performance evaluation",
    2.0, 4.3, 9.3, 1.1,
    GREEN
)

add_text(
    slide,
    "Final outputs are presented through an interactive Streamlit dashboard.",
    1.0, 5.9, 11.3, 0.5,
    17, GREY, False,
    PP_ALIGN.CENTER
)


# -------------------------------------------------
# SLIDE 5 - METHODOLOGY
# -------------------------------------------------

slide = new_slide("SIMULATION METHODOLOGY", 5)

add_bullet_list(
    slide,
    [
        "Generate 100 simulated highway scenarios.",
        "Consider vehicle speed, obstacle distance, relative speed and traffic density.",
        "Simulate Normal, Fog, Rain and Low Light visibility conditions.",
        "Calculate camera and radar detection confidence values.",
        "Estimate collision risk using simplified TTC and distance-based rules.",
        "Analyse occlusion, sensor failures and system reliability.",
        "Generate driver warnings and priority-based overtaking decisions."
    ],
    0.8, 1.35, 11.7,
    17, 0.78
)


# -------------------------------------------------
# SLIDE 6 - SENSOR AND RISK ANALYSIS
# -------------------------------------------------

slide = new_slide("SENSOR DETECTION & COLLISION RISK", 6)

add_chart(
    slide,
    "sensor_detection.png",
    0.7, 1.5, 5.7, 4.1
)

add_chart(
    slide,
    "collision_risk.png",
    6.8, 1.5, 5.7, 4.1
)

add_text(
    slide,
    "Detection: 57 reliable | 43 uncertain",
    0.9, 5.85, 5.5, 0.5,
    16, GREEN, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "Risk: 45 low | 8 moderate | 34 high | 13 critical",
    6.7, 5.85, 5.9, 0.5,
    15, ORANGE, True,
    PP_ALIGN.CENTER
)


# -------------------------------------------------
# SLIDE 7 - OCCLUSION AND FAILURE
# -------------------------------------------------

slide = new_slide("OCCLUSION & SENSOR FAILURE ANALYSIS", 7)

add_chart(
    slide,
    "system_reliability.png",
    0.8, 1.45, 7.0, 4.7
)

add_card(
    slide,
    "38",
    "Reliable Detection",
    8.3, 1.65, 3.2, 0.95,
    GREEN
)

add_card(
    slide,
    "37",
    "Uncertain Detection",
    8.3, 2.85, 3.2, 0.95,
    ORANGE
)

add_card(
    slide,
    "15",
    "Degraded Mode",
    8.3, 4.05, 3.2, 0.95,
    RED
)

add_card(
    slide,
    "10",
    "Unreliable Detection",
    8.3, 5.25, 3.2, 0.95,
    RED
)


# -------------------------------------------------
# SLIDE 8 - OVERTAKING DECISION
# -------------------------------------------------

slide = new_slide("INTELLIGENT OVERTAKING DECISION", 8)

add_chart(
    slide,
    "overtaking_decisions.png",
    0.5, 1.4, 7.4, 4.9
)

add_text(
    slide,
    "DECISION PRIORITY",
    8.2, 1.55, 4.0, 0.5,
    18, ACCENT, True
)

add_bullet_list(
    slide,
    [
        "Critical risk: Abort overtaking.",
        "High risk: Abort overtaking.",
        "Uncertain sensors: Wait.",
        "Restricted visibility: Wait.",
        "Heavy traffic: Wait.",
        "Close obstacle: Reduce speed.",
        "Otherwise: Conditional overtaking."
    ],
    8.15, 2.2, 4.5,
    14, 0.55
)


# -------------------------------------------------
# SLIDE 9 - PERFORMANCE RESULTS
# -------------------------------------------------

slide = new_slide("PERFORMANCE EVALUATION", 9)

metrics = [
    ("100", "Simulated Scenarios"),
    ("47", "Abort Decisions"),
    ("42", "Sensor Uncertainty Warnings"),
    ("5", "Restricted Visibility Warnings"),
    ("3", "Reduce Speed Decisions"),
    ("2", "Conditional Overtaking Decisions")
]

positions = [
    (0.8, 1.6), (4.65, 1.6), (8.5, 1.6),
    (0.8, 4.0), (4.65, 4.0), (8.5, 4.0)
]

for (value, label), (x, y) in zip(metrics, positions):

    add_card(
        slide,
        value,
        label,
        x, y, 3.4, 1.7,
        ACCENT
    )

add_text(
    slide,
    "Results represent the implemented simulation, not real-world safety validation.",
    1.0, 6.3, 11.2, 0.4,
    13, GREY, False,
    PP_ALIGN.CENTER
)


# -------------------------------------------------
# SLIDE 10 - DASHBOARD AND CONCLUSION
# -------------------------------------------------

slide = new_slide("DASHBOARD & CONCLUSION", 10)

add_card(
    slide,
    "INTERACTIVE DASHBOARD",
    "Overview | Collision Risk Analysis | Sensor Performance | Overtaking Decisions | Driver Warnings | Scenario Explorer",
    0.8, 1.5, 5.6, 2.0
)

add_card(
    slide,
    "FUTURE ENHANCEMENTS",
    "Real-time camera and radar integration, computer vision, advanced sensor fusion and real-world validation.",
    6.9, 1.5, 5.6, 2.0,
    GREEN
)

add_text(
    slide,
    "CONCLUSION",
    1.0, 4.1, 11.0, 0.5,
    22, ACCENT, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "The prototype demonstrates a simulation-based ADAS framework that analyses highway conditions, evaluates sensor reliability and generates explainable overtaking recommendations.",
    1.2, 4.8, 10.9, 1.0,
    19, WHITE, False,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "THANK YOU",
    2.0, 6.25, 9.3, 0.45,
    23, GREEN, True,
    PP_ALIGN.CENTER
)


# -------------------------------------------------
# SAVE PRESENTATION
# -------------------------------------------------

prs.save(OUTPUT_FILE)

print("=" * 55)
print("PS16 ADAS POWERPOINT GENERATED SUCCESSFULLY")
print("=" * 55)
print("Total Slides:", len(prs.slides))
print("Output File:", OUTPUT_FILE)
print("Presentation saved successfully.")
