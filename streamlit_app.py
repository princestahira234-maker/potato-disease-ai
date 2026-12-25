
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

st.set_page_config(
    page_title="SmartFarm PotatoGuard AI",
    page_icon="🌾",
    layout="wide"
)

# ==============================
# PROFESSIONAL DESIGN
# ==============================

st.markdown("""
<style>
:root {
    --forest:#063b27;
    --forest2:#0b5134;
    --green:#138a43;
    --mint:#eaf7ee;
    --ink:#17251d;
    --muted:#66766d;
    --border:#e4ece6;
    --canvas:#f4f8f5;
}

.stApp,[data-testid="stAppViewContainer"] {
    background:var(--canvas);
    color:var(--ink);
}

[data-testid="stHeader"] {
    background:rgba(244,248,245,.94);
}

.block-container {
    max-width:1500px;
    padding:1.6rem 2rem 2.8rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#042f20,#07502f 58%,#063722);
    border-right:1px solid rgba(255,255,255,.08);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top:1.1rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1 {
    color:#f5fff7!important;
}

.sidebar-brand {
    text-align:center;
    padding:1.1rem .55rem 1.25rem;
    margin-bottom:1rem;
    border-bottom:1px solid rgba(255,255,255,.15);
}

.sidebar-brand .leaf {
    font-size:2.6rem;
}

.sidebar-brand .brand-name {
    color:white;
    font-size:1.35rem;
    font-weight:850;
}

.sidebar-brand .brand-sub {
    color:#d5efdd;
    font-size:.88rem;
    font-weight:650;
}

.sidebar-tagline {
    margin-top:2.5rem;
    padding:1rem .4rem;
    text-align:center;
    color:#d9f1df;
    font-size:.9rem;
    font-weight:650;
    border-top:1px solid rgba(255,255,255,.14);
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color:#cfe8d7;
    text-transform:uppercase;
    letter-spacing:1px;
    font-size:.73rem;
    font-weight:800;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap:.45rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label {
    background:rgba(255,255,255,.045);
    border:1px solid rgba(255,255,255,.07);
    border-radius:11px;
    padding:.55rem .7rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background:rgba(255,255,255,.13);
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label p {
    color:#f4fff7!important;
    font-weight:650;
}

/* TOP STATUS */
.top-status {
    display:flex;
    justify-content:flex-end;
    align-items:center;
    gap:.65rem;
    margin-bottom:.75rem;
}

.status-pill {
    background:#e3f7e9;
    color:#087438;
    border:1px solid #c7ebd1;
    border-radius:30px;
    padding:.35rem .8rem;
    font-size:.76rem;
    font-weight:800;
}

.status-leaf {
    display:inline-flex;
    width:34px;
    height:34px;
    align-items:center;
    justify-content:center;
    border-radius:50%;
    color:white;
    background:var(--forest);
}

/* HOME HERO */
.hero {
    min-height:255px;
    display:flex;
    align-items:center;
    overflow:hidden;
    border-radius:21px;
    padding:2.2rem 2.4rem;
    background:
    linear-gradient(90deg,rgba(3,48,29,.96),rgba(5,76,39,.88) 48%,rgba(5,76,39,.25)),
    url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1600&q=85");
    background-size:cover;
    background-position:center;
    box-shadow:0 14px 34px rgba(4,58,31,.18);
}

.hero-content {max-width:620px;}
.hero-eyebrow {
    color:#d6f5a8;
    font-size:.78rem;
    font-weight:850;
    letter-spacing:1.7px;
    text-transform:uppercase;
}

.hero-title {
    color:white;
    font-size:clamp(2rem,4vw,3.15rem);
    line-height:1.06;
    font-weight:900;
    letter-spacing:-1.4px;
    margin:0;
}

.hero-title span {color:#d8f5a5;}

.hero-copy {
    color:#f0f9f2;
    font-size:1rem;
    margin:.85rem 0 1.1rem;
}

.hero-note {
    display:inline-block;
    color:white;
    background:#159447;
    border-radius:30px;
    padding:.55rem 1rem;
    font-size:.85rem;
    font-weight:800;
}

/* COMMON CARDS */
.ui-card,.metric-wrap {
    background:white;
    border:1px solid var(--border);
    border-radius:16px;
    box-shadow:0 7px 22px rgba(11,58,34,.055);
}

.ui-card {
    padding:1.15rem;
    height:100%;
    margin-bottom:.8rem;
}

.ui-card h3 {
    color:var(--forest);
    margin:.2rem 0 .45rem;
    font-size:1.08rem;
}

.ui-card p {
    color:#5d6e64;
    font-size:.9rem;
}

.metric-wrap {
    padding:1rem .7rem;
    text-align:center;
    min-height:118px;
}

.metric-icon {font-size:1.55rem;}
.metric-label {
    color:#52645a;
    font-size:.82rem;
    font-weight:700;
}
.metric-value {
    color:var(--forest);
    font-size:1.55rem;
    font-weight:900;
}

.section-heading {
    color:var(--forest);
    font-size:1.35rem;
    font-weight:820;
    margin:1.3rem 0 .8rem;
}

.page-heading {
    color:var(--forest);
    font-size:clamp(1.65rem,2.5vw,2.25rem);
    font-weight:850;
}

.page-subtitle {
    color:var(--muted);
    font-size:.98rem;
    margin-bottom:1.35rem;
}

.feature-icon {
    display:inline-flex;
    width:48px;
    height:48px;
    align-items:center;
    justify-content:center;
    border-radius:13px;
    background:#e8f7ed;
    color:#118342;
    font-size:1.55rem;
    margin-bottom:.7rem;
}

/* DETECTION */
.upload-panel {
    background:#f0faf3;
    border:1.5px dashed #75bd8b;
    border-radius:16px;
    padding:1rem;
    margin-bottom:1rem;
}

.result-panel {
    background:white;
    border:1px solid var(--border);
    border-radius:17px;
    overflow:hidden;
    box-shadow:0 7px 22px rgba(11,58,34,.06);
}

.result-header {
    color:white;
    background:linear-gradient(90deg,#07542f,#159447);
    padding:.85rem 1.1rem;
    font-size:1.02rem;
    font-weight:850;
}

.result-body {padding:1.15rem;}

.result-name {
    color:var(--forest);
    font-size:1.45rem;
    font-weight:900;
}

.risk-pill {
    display:inline-block;
    border-radius:30px;
    padding:.28rem .7rem;
    font-size:.75rem;
    font-weight:850;
    background:#fff0ed;
    color:#c33a32;
}

.risk-low {background:#e7f8ec;color:#087438;}
.risk-medium {background:#fff6df;color:#9a6700;}

.confidence-track {
    height:11px;
    border-radius:20px;
    background:#e8eee9;
    overflow:hidden;
    margin:.45rem 0 .85rem;
}

.confidence-fill {
    height:100%;
    border-radius:20px;
    background:linear-gradient(90deg,#08763a,#26b65a);
}

.severity-box {
    border-radius:12px;
    padding:.8rem .9rem;
    background:#fff0ef;
    border:1px solid #f5d0cc;
    color:#a52b27;
    font-weight:750;
    margin-top:.8rem;
}

.severity-box.low {
    background:#eaf8ee;
    border-color:#ccebd5;
    color:#087438;
}

.severity-box.medium {
    background:#fff7e5;
    border-color:#f4e1ad;
    color:#946300;
}

/* DISEASE GUIDE */
.disease-card {
    overflow:hidden;
    background:white;
    border:1px solid var(--border);
    border-radius:15px;
    box-shadow:0 7px 20px rgba(11,58,34,.055);
    height:100%;
}

.disease-image {
    height:125px;
    border-radius:12px 12px 0 0;
    background-size:cover;
    background-position:center;
}

.disease-card-title {
    background:#07532f;
    color:white;
    text-align:center;
    padding:.65rem;
    font-weight:850;
    font-size:1.05rem;
}

.disease-card-body {padding:1rem;}

.disease-detail {
    color:#26372d;
    font-size:.87rem;
    margin:.7rem 0;
    line-height:1.55;
}

.disease-detail strong {color:#08763a;}

/* ABOUT */
.about-hero {
    display:flex;
    align-items:center;
    gap:1.4rem;
    min-height:190px;
    border-radius:19px;
    padding:2rem;
    color:white;
    background:
    linear-gradient(100deg,rgba(3,52,30,.97),rgba(7,105,49,.86)),
    url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1400&q=80");
    background-size:cover;
    background-position:center;
}

.about-hero h1 {
    color:white;
    font-size:clamp(1.8rem,3vw,2.6rem);
    line-height:1.12;
}

.about-hero p {color:#e5f5e9;}
.about-mark {font-size:4rem;}

.stack-chip {
    display:inline-block;
    background:#f0f7f2;
    border:1px solid #e0ebe3;
    color:#254333;
    border-radius:11px;
    padding:.65rem .8rem;
    margin:.25rem;
    font-weight:750;
}

/* STREAMLIT WIDGETS */
[data-testid="stMetric"] {
    background:white;
    border:1px solid var(--border);
    border-radius:15px;
    padding:.9rem 1rem;
}

[data-testid="stMetricLabel"] {color:var(--muted);}
[data-testid="stMetricValue"] {color:var(--forest);font-weight:850;}

[data-testid="stFileUploader"] {
    background:#f0faf3;
    border:1.5px dashed #75bd8b;
    border-radius:14px;
    padding:.8rem;
}

[data-testid="stImage"] img {border-radius:12px;}

[data-testid="stProgress"] > div > div {
    background:linear-gradient(90deg,#08763a,#26b65a);
}

[data-testid="stAlert"] {border-radius:12px;}

.stButton > button {
    background:linear-gradient(90deg,#08713d,#159447);
    color:white;
    border:0;
    border-radius:10px;
    font-weight:750;
}

.stButton > button:hover {
    background:#075b32;
    color:white;
    border:0;
}

/* FOOTER */
.footer {
    border-top:1px solid var(--border);
    margin-top:2.5rem;
    padding:1.4rem 0 .4rem;
    text-align:center;
    color:var(--muted);
    font-size:.86rem;
}

/* RESPONSIVE */
@media(max-width:900px) {
    .block-container {padding:1.2rem 1rem 2rem;}
    .hero {min-height:220px;padding:1.7rem;}
    .about-hero {padding:1.5rem;}
}

@media(max-width:600px) {
    .block-container {padding:.9rem .7rem 1.7rem;}
    .hero {min-height:200px;padding:1.25rem;}
    .hero-title {font-size:1.9rem;}
    .about-mark {font-size:2.5rem;}
    .about-hero {gap:.8rem;padding:1.2rem;}
}
</style>
""", unsafe_allow_html=True)


# ==============================
# LOAD MODEL - ORIGINAL LOGIC
# ==============================

@st.cache_resource
def load_model():

    model = tf.keras.models.load_model(
        "potato_disease_model.keras",
        compile=False
    )

    return model


model = load_model()


class_names = [
    "Early Blight",
    "Late Blight",
    "Healthy"
]


# ==============================
# SIDEBAR
# ==============================

st.sidebar.markdown("""
<div class="sidebar-brand">
    <div class="leaf">🌿</div>
    <div class="brand-name">SmartFarm</div>
    <div class="brand-sub">PotatoGuard AI</div>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Detection",
        "📚 Disease Guide",
        "ℹ️ About"
    ]
)

st.sidebar.markdown("""
<div class="sidebar-tagline">
    🌱<br>
    AI for a<br>
    Healthier Harvest
</div>
""", unsafe_allow_html=True)


st.markdown("""
<div class="top-status">
    <span class="status-pill">● System Online</span>
    <span class="status-leaf">🌿</span>
</div>
""", unsafe_allow_html=True)


# ==============================
# HOME PAGE
# ==============================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-content">
            <div class="hero-eyebrow">AI-Powered Agriculture</div>
            <div class="hero-title">
                SmartFarm<br>
                <span>PotatoGuard AI</span>
            </div>
            <div class="hero-copy">
                Intelligent Potato Disease Detection<br>
                using Deep Learning
            </div>
            <div class="hero-note">
                🌱 Smart Farming · Healthier Harvest
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    c1,c2,c3,c4 = st.columns(4)

    metrics = [
        (c1,"🌿","Disease Classes","3"),
        (c2,"🧠","AI Model","CNN"),
        (c3,"🖼️","Image Size","224×224"),
        (c4,"✅","Status","Active")
    ]

    for col,icon,label,value in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-wrap">
                <div class="metric-icon">{icon}</div>
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-heading">🌿 Platform Features</div>',
        unsafe_allow_html=True
    )

    f1,f2 = st.columns(2)

    with f1:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">🔎</div>
            <h3>Disease Detection</h3>
            <p>Detect potato leaf diseases through AI-powered image analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">📊</div>
            <h3>Confidence Analysis</h3>
            <p>Review prediction confidence and understand the model output.</p>
        </div>
        """, unsafe_allow_html=True)

    f3,f4 = st.columns(2)

    with f3:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">📚</div>
            <h3>Disease Guide</h3>
            <p>Explore symptoms, causes, prevention and management guidance.</p>
        </div>
        """, unsafe_allow_html=True)

    with f4:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">🌱</div>
            <h3>Farmer-Friendly Platform</h3>
            <p>A simple interface designed to support healthier crop decisions.</p>
        </div>
        """, unsafe_allow_html=True)


# ==============================
# DETECTION PAGE
# ==============================

elif page == "🔍 Detection":

    st.markdown(
        '<div class="page-heading">🌿 Disease Detection</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">Upload a potato leaf image to detect disease using AI.</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload Potato Leaf Image",
        type=["jpg","jpeg","png"]
    )

    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        ).convert("RGB")

        # ORIGINAL PREPROCESSING

        img = image.resize((224,224))
        img = np.array(img)
        img = img.astype("float32") / 255.0
        img = np.expand_dims(img,axis=0)

        # ORIGINAL PREDICTION

        prediction = model.predict(
            img,
            verbose=0
        )

        index = np.argmax(prediction)
        predicted_class = class_names[index]

        confidence = float(
            np.max(prediction)
        ) * 100

        # ORIGINAL SEVERITY LOGIC

        if predicted_class == "Healthy":
            severity = "Low"
        elif predicted_class == "Early Blight":
            severity = "Medium"
        else:
            severity = "High"

        left,right = st.columns([1.05,1],gap="large")

        with left:

            st.markdown(
                '<div class="section-heading">👁️ Uploaded Image</div>',
                unsafe_allow_html=True
            )

            st.image(
                image,
                use_container_width=True
            )

        with right:

            st.markdown("""
            <div class="result-panel">
                <div class="result-header">
                    🤖 Prediction Result
                </div>
                <div class="result-body">
            """, unsafe_allow_html=True)

            st.markdown(
                f'<div class="result-name">{predicted_class}</div>',
                unsafe_allow_html=True
            )

            if severity == "Low":
                risk_class = "risk-low"
                risk_label = "Healthy"
                severity_class = "low"
            elif severity == "Medium":
                risk_class = "risk-medium"
                risk_label = "Moderate Risk"
                severity_class = "medium"
            else:
                risk_class = ""
                risk_label = "High Risk"
                severity_class = ""

            st.markdown(
                f'<span class="risk-pill {risk_class}">{risk_label}</span>',
                unsafe_allow_html=True
            )

            st.write("")

            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;">
                <span style="font-weight:700;color:#52645a;">
                    Confidence Score
                </span>
                <strong>{confidence:.2f}%</strong>
            </div>
            <div class="confidence-track">
                <div class="confidence-fill"
                style="width:{confidence:.2f}%;"></div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(
                f'<div class="severity-box {severity_class}">⚠️ Disease Severity: {severity}</div>',
                unsafe_allow_html=True
            )

            st.markdown("</div></div>", unsafe_allow_html=True)

            if confidence >= 85:
                st.success("High Confidence Prediction")
            elif confidence >= 70:
                st.warning("Moderate Confidence Prediction")
            else:
                st.error("Low Confidence - Upload Clear Image")

        st.markdown(
            '<div class="section-heading">🌱 Recommended Actions</div>',
            unsafe_allow_html=True
        )

        # ORIGINAL RECOMMENDATIONS

        if predicted_class == "Healthy":

            st.info("""
            ✅ Plant is healthy.

            • Continue monitoring

            • Maintain irrigation

            • Keep field clean
            """)

        elif predicted_class == "Early Blight":

            st.warning("""
            ⚠️ Early Blight Management:

            • Remove infected leaves

            • Improve air circulation

            • Apply suitable fungicide

            • Monitor nearby plants
            """)

        else:

            st.error("""
            🚨 Late Blight Management:

            • Remove infected plants

            • Apply fungicide quickly

            • Check surrounding crops
            """)

        st.markdown(
            '<div class="section-heading">📋 AI Analysis Summary</div>',
            unsafe_allow_html=True
        )

        s1,s2,s3 = st.columns(3)

        with s1:
            st.metric("Disease",predicted_class)

        with s2:
            st.metric("Accuracy",f"{confidence:.1f}%")

        with s3:
            st.metric("Status","Completed")

    else:

        st.markdown("""
        <div class="upload-panel">
            <div style="text-align:center;padding:1.2rem 0;">
                <div style="font-size:2.5rem;">☁️</div>
                <h3 style="color:#07532f;">Upload Potato Leaf Image</h3>
                <p style="color:#62766a;">
                    Choose a JPG, JPEG or PNG image to begin AI analysis.
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==============================
# DISEASE GUIDE PAGE
# ==============================

elif page == "📚 Disease Guide":

    st.markdown(
        '<div class="page-heading">🌿 Disease Guide</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">Learn about common potato diseases and how to manage them.</div>',
        unsafe_allow_html=True
    )

    d1,d2,d3 = st.columns(3,gap="medium")

    with d1:

        st.markdown("""
        <div class="disease-card">
            <div class="disease-image"
            style="background-image:url('https://images.unsplash.com/photo-1501004318641-b39e6451bec6?auto=format&fit=crop&w=700&q=80');">
            </div>
            <div class="disease-card-title">Early Blight</div>
            <div class="disease-card-body">
                <div class="disease-detail">
                    <strong>✚ Symptoms:</strong><br>
                    Brown circular spots on leaves, yellowing around infected area and leaf dropping.
                </div>
                <div class="disease-detail">
                    <strong>✚ Causes:</strong><br>
                    Alternaria fungus, warm humid conditions and poor field management.
                </div>
                <div class="disease-detail">
                    <strong>✚ Prevention:</strong><br>
                    Crop rotation, remove infected leaves and maintain plant spacing.
                </div>
                <div class="disease-detail">
                    <strong>✚ Treatment:</strong><br>
                    Apply recommended fungicide and improve air circulation.
                </div>
            </div>
        </div>
        """,unsafe_allow_html=True)

    with d2:

        st.markdown("""
        <div class="disease-card">
            <div class="disease-image"
            style="background-image:url('https://images.unsplash.com/photo-1416879595882-3373a0480b5b?auto=format&fit=crop&w=700&q=80');">
            </div>
            <div class="disease-card-title">Late Blight</div>
            <div class="disease-card-body">
                <div class="disease-detail">
                    <strong>✚ Symptoms:</strong><br>
                    Dark brown patches, water soaked lesions and fast disease spreading.
                </div>
                <div class="disease-detail">
                    <strong>✚ Causes:</strong><br>
                    Phytophthora infestans, high humidity and excess moisture.
                </div>
                <div class="disease-detail">
                    <strong>✚ Prevention:</strong><br>
                    Healthy seed selection, proper drainage and regular monitoring.
                </div>
                <div class="disease-detail">
                    <strong>✚ Treatment:</strong><br>
                    Immediate fungicide application and remove infected plants.
                </div>
            </div>
        </div>
        """,unsafe_allow_html=True)

    with d3:

        st.markdown("""
        <div class="disease-card">
            <div class="disease-image"
            style="background-image:url('https://images.unsplash.com/photo-1466692476868-aef1dfb1e735?auto=format&fit=crop&w=700&q=80');">
            </div>
            <div class="disease-card-title">Healthy Plant</div>
            <div class="disease-card-body">
                <div class="disease-detail">
                    <strong>✔ Indicators:</strong><br>
                    Green leaves, no spots and strong growth.
                </div>
                <div class="disease-detail">
                    <strong>✔ Best Practices:</strong><br>
                    Balanced fertilizer, proper irrigation and regular inspection.
                </div>
            </div>
        </div>
        """,unsafe_allow_html=True)


# ==============================
# ABOUT PAGE
# ==============================

elif page == "ℹ️ About":

    st.markdown("""
    <div class="about-hero">
        <div class="about-mark">🌿</div>
        <div>
            <h1>About SmartFarm<br>PotatoGuard AI</h1>
            <p>Smarter Farming. Healthier Harvest.</p>
        </div>
    </div>
    """,unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="ui-card">
        <h3>🌾 Project Overview</h3>
        <p>
        SmartFarm PotatoGuard AI is an AI based agriculture system designed
        to detect potato leaf diseases using Deep Learning and Computer Vision.
        </p>
    </div>
    """,unsafe_allow_html=True)

    st.write("")

    a1,a2,a3 = st.columns(3)

    with a1:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">🧠</div>
            <h3>Our Technology</h3>
            <p>Deep Learning &amp; Computer Vision</p>
        </div>
        """,unsafe_allow_html=True)

    with a2:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">✅</div>
            <h3>Key Benefits</h3>
            <p>High Accuracy &amp; Early Detection</p>
        </div>
        """,unsafe_allow_html=True)

    with a3:
        st.markdown("""
        <div class="ui-card">
            <div class="feature-icon">🌱</div>
            <h3>Our Mission</h3>
            <p>Support Sustainable Agriculture</p>
        </div>
        """,unsafe_allow_html=True)

    st.write("")

    stack_col,mission_col = st.columns([1,1.15])

    with stack_col:
        st.markdown("""
        <div class="ui-card">
            <h3>Development Stack</h3>
            <span class="stack-chip">🐍 Python</span>
            <span class="stack-chip">🧠 TensorFlow</span>
            <span class="stack-chip">🌐 Streamlit</span>
            <span class="stack-chip">🖼️ Pillow</span>
            <span class="stack-chip">🔢 NumPy</span>
        </div>
        """,unsafe_allow_html=True)

    with mission_col:
        st.markdown("""
        <div class="ui-card" style="
            min-height:170px;
            display:flex;
            flex-direction:column;
            justify-content:center;
            background:linear-gradient(120deg,#e8f7ed,#f8fcf9);
        ">
            <h3>🌿 Together for Sustainable Agriculture</h3>
            <p>AI-powered insights for healthier crops and more informed farming decisions.</p>
        </div>
        """,unsafe_allow_html=True)


# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">
    <strong style="color:#07532f;">
        🌾 SmartFarm PotatoGuard AI
    </strong><br>
    Intelligent Potato Disease Detection System<br>
    Powered by Deep Learning &amp; Computer Vision<br><br>
    © 2026 Smart Agriculture Initiative
</div>
""",unsafe_allow_html=True)
