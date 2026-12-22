import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image


# ==============================
# PAGE CONFIG — KEEP AS DEPLOYED
# ==============================

st.set_page_config(
    page_title="SmartFarm PotatoGuard AI",
    page_icon="🌾",
    layout="wide"
)


# ==============================
# UI DESIGN — PRESENTATION ONLY
# ==============================

st.markdown("""
<style>
/* App background and base typography */
.stApp {
    background:
        radial-gradient(circle at 85% 5%, rgba(67, 125, 77, 0.10), transparent 28%),
        linear-gradient(145deg, #f5f8f2 0%, #edf3eb 52%, #f8faf6 100%);
    color: #183629;
}
.block-container {
    max-width: 1440px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
h1, h2, h3, h4 {
    color: #173c2b;
    letter-spacing: -0.025em;
}
p, li, label {
    color: #40594a;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #102c20 0%, #173d2b 58%, #0e281d 100%);
    border-right: 1px solid rgba(255,255,255,0.08);
}
section[data-testid="stSidebar"] * {
    color: #f4f8f1 !important;
}
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #c5d8c8 !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 10px 12px;
    margin: 5px 0;
    transition: all .18s ease;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(89, 174, 104, 0.20);
    border-color: rgba(143, 211, 145, 0.45);
}

/* Brand and hero */
.brand-kicker {
    color: #a8d7ad;
    font-size: 0.76rem;
    font-weight: 750;
    letter-spacing: .16em;
    text-transform: uppercase;
    margin-bottom: 8px;
}
.hero {
    position: relative;
    overflow: hidden;
    padding: 46px 48px;
    border-radius: 26px;
    color: #f7fff6;
    background:
        radial-gradient(circle at 83% 20%, rgba(157, 218, 123, .22), transparent 23%),
        radial-gradient(circle at 95% 100%, rgba(91, 159, 88, .28), transparent 30%),
        linear-gradient(118deg, #102c20 0%, #174b31 54%, #28633d 100%);
    border: 1px solid rgba(255,255,255,.10);
    box-shadow: 0 18px 45px rgba(20, 57, 37, .16);
}
.hero:after {
    content: "🌿";
    position: absolute;
    right: 5%;
    bottom: -35px;
    font-size: 150px;
    opacity: .12;
    transform: rotate(-18deg);
}
.hero h1 {
    color: #ffffff !important;
    font-size: clamp(2rem, 4vw, 3.45rem);
    line-height: 1.08;
    margin: 8px 0 12px 0;
    font-weight: 800;
}
.hero .accent { color: #a9e77c; }
.hero p {
    color: #e0eee1 !important;
    font-size: 1.08rem;
    max-width: 680px;
    line-height: 1.65;
}
.hero-note {
    display: inline-block;
    margin-top: 12px;
    padding: 8px 13px;
    border: 1px solid rgba(207,239,190,.25);
    background: rgba(255,255,255,.08);
    border-radius: 999px;
    color: #e8f7df;
    font-size: .82rem;
}

/* Section headers and cards */
.section-heading {
    color: #173c2b;
    font-size: 1.55rem;
    font-weight: 800;
    letter-spacing: -.025em;
    margin: 8px 0 5px 0;
}
.section-subtitle {
    color: #6b8071;
    margin-bottom: 18px;
    font-size: .96rem;
}
.info-card, .feature-card, .result-card, .disease-card, .about-card {
    background: rgba(255,255,255,.91);
    border: 1px solid #dce8dc;
    border-radius: 19px;
    padding: 22px;
    box-shadow: 0 8px 24px rgba(28, 67, 43, .055);
    height: 100%;
}
.feature-icon {
    width: 42px;
    height: 42px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    background: #e8f3e5;
    font-size: 1.25rem;
    margin-bottom: 12px;
}
.feature-title {
    color: #1c4931;
    font-size: 1.03rem;
    font-weight: 750;
    margin-bottom: 5px;
}
.feature-copy {
    color: #6a7d6d;
    font-size: .9rem;
    line-height: 1.5;
}
.metric-panel {
    background: rgba(255,255,255,.94);
    border: 1px solid #dce8dc;
    border-radius: 17px;
    padding: 17px 18px;
    box-shadow: 0 7px 20px rgba(28, 67, 43, .045);
    min-height: 112px;
}
.metric-label {
    color: #718476;
    font-size: .78rem;
    font-weight: 700;
    letter-spacing: .07em;
    text-transform: uppercase;
}
.metric-value {
    color: #1d4b31;
    font-size: 1.55rem;
    font-weight: 800;
    margin-top: 7px;
}
.metric-caption {
    color: #819084;
    font-size: .78rem;
    margin-top: 2px;
}

/* Buttons and inputs */
.stButton > button {
    background: linear-gradient(105deg, #237344, #3b9654);
    color: white !important;
    border: 0;
    border-radius: 12px;
    padding: .62rem 1.2rem;
    font-weight: 700;
    box-shadow: 0 6px 15px rgba(35, 115, 68, .17);
    transition: transform .18s ease, box-shadow .18s ease;
}
.stButton > button:hover {
    color: white !important;
    border: 0;
    transform: translateY(-1px);
    box-shadow: 0 9px 20px rgba(35, 115, 68, .24);
}
[data-testid="stFileUploader"] section {
    background: #f9fcf8;
    border: 1.5px dashed #a9c8ad;
    border-radius: 16px;
}
[data-testid="stFileUploader"] section:hover {
    border-color: #398354;
}
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #3b9654, #9bcf66);
}
div[data-testid="stMetric"] {
    background: #fff;
    border: 1px solid #dce8dc;
    border-radius: 15px;
    padding: 14px 16px;
}

/* Detection and disease labels */
.eyebrow {
    color: #6e8a73;
    font-size: .75rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .12em;
}
.prediction-title {
    color: #183e2a;
    font-size: 1.55rem;
    font-weight: 850;
    margin: 5px 0;
}
.soft-divider {
    border: 0;
    border-top: 1px solid #e4ece3;
    margin: 16px 0;
}
.disease-tag {
    display: inline-block;
    border-radius: 999px;
    padding: 5px 10px;
    background: #edf5e9;
    color: #2d6c3e;
    font-size: .75rem;
    font-weight: 750;
}
.footer {
    margin-top: 48px;
    padding: 22px 12px;
    border-top: 1px solid #dce8dc;
    text-align: center;
    color: #7a8c7d;
    font-size: .84rem;
}
@media (max-width: 768px) {
    .hero { padding: 30px 24px; }
    .hero h1 { font-size: 2rem; }
    .info-card, .feature-card, .result-card, .disease-card, .about-card {
        padding: 17px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==============================
# LOAD MODEL — SAME MODEL/LOGIC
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
# SIDEBAR — SAME PAGE ROUTING
# ==============================

with st.sidebar:
    st.markdown("""
    <div style="padding: 10px 4px 22px 4px;">
        <div style="font-size: 2.2rem;">🌱</div>
        <div style="font-size: 1.35rem; font-weight: 850; color: #ffffff;">
            SmartFarm
        </div>
        <div style="font-size: .88rem; color: #b9d9bd;">
            PotatoGuard AI
        </div>
        <div style="height: 1px; background: rgba(255,255,255,.15); margin-top: 18px;"></div>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🔍 Detection",
            "📚 Disease Guide",
            "ℹ️ About"
        ],
        label_visibility="collapsed"
    )

    st.markdown("""
    <div style="
        margin-top: 35px;
        padding: 15px;
        border-radius: 15px;
        background: rgba(255,255,255,.07);
        border: 1px solid rgba(255,255,255,.10);
    ">
        <div style="font-weight: 750; color: #d9f0d6;">🌿 AI for smarter agriculture</div>
        <div style="font-size: .78rem; color: #bfd4c1; margin-top: 6px; line-height: 1.5;">
            Supporting potato crop awareness through image-based AI analysis.
        </div>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# HOME PAGE — UI REDESIGN
# ==============================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <div class="brand-kicker">AI-powered crop health assistant</div>
        <h1>SmartFarm<br><span class="accent">PotatoGuard AI</span></h1>
        <p>
            Intelligent potato leaf disease detection using deep learning
            and computer vision. Upload a leaf image to explore an AI-based
            prediction and practical crop-care information.
        </p>
        <div class="hero-note">🌱 Early Blight&nbsp;&nbsp; • &nbsp;&nbsp;Late Blight&nbsp;&nbsp; • &nbsp;&nbsp;Healthy</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-heading">At a glance</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">A quick overview of the current model configuration.</div>',
        unsafe_allow_html=True
    )

    m1, m2, m3, m4 = st.columns(4)
    metric_data = [
        ("DISEASE CLASSES", "03", "Early Blight · Late Blight · Healthy"),
        ("AI ARCHITECTURE", "CNN", "MobileNetV2 transfer learning"),
        ("INPUT SIZE", "224 × 224", "RGB leaf image"),
        ("APPLICATION", "Active", "Streamlit interface")
    ]

    for col, data in zip([m1, m2, m3, m4], metric_data):
        with col:
            st.markdown(f"""
            <div class="metric-panel">
                <div class="metric-label">{data[0]}</div>
                <div class="metric-value">{data[1]}</div>
                <div class="metric-caption">{data[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-heading">Designed for potato crop awareness</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Explore the key capabilities available in this demonstration.</div>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)
    features = [
        ("🔬", "AI image prediction", "Analyze an uploaded potato leaf image and view the model’s predicted class."),
        ("📊", "Confidence score", "Review the model confidence associated with the predicted class."),
        ("🌿", "Disease information", "Explore symptoms, prevention information and suggested management actions.")
    ]

    for col, item in zip([f1, f2, f3], features):
        with col:
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{item[0]}</div>
                <div class="feature-title">{item[1]}</div>
                <div class="feature-copy">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="info-card">
        <div class="eyebrow">How it works</div>
        <h3 style="margin: 7px 0 8px 0;">From leaf image to AI prediction</h3>
        <p style="margin-bottom: 0;">
            Upload a potato leaf image, let the trained model process the image,
            and review the predicted class, confidence score and relevant
            crop-care information.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# DETECTION PAGE — UI REDESIGN
# Prediction pipeline kept as existing
# ==============================

elif page == "🔍 Detection":

    st.markdown('<div class="brand-kicker">PotatoGuard AI · Image analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading" style="font-size:2rem;">Potato Leaf Disease Detection</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Upload a clear potato leaf image to receive an AI-based class prediction.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card" style="margin-bottom: 18px;">
        <span class="disease-tag">SUPPORTED IMAGE TYPES · JPG · JPEG · PNG</span>
        <p style="margin: 12px 0 0 0;">
            For a more useful result, upload a well-lit image where the potato leaf
            is visible and in focus.
        </p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload Potato Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file).convert("RGB")

        col1, col2 = st.columns([1.02, 1], gap="large")

        with col1:
            st.markdown("""
            <div class="info-card">
                <div class="eyebrow">Input image</div>
                <h3 style="margin: 5px 0 12px 0;">Uploaded potato leaf</h3>
            </div>
            """, unsafe_allow_html=True)
            st.image(image, use_container_width=True)

        # SAME PREPROCESSING AS EXISTING CODE
        img = image.resize((224, 224))
        img = np.array(img)
        img = img.astype("float32") / 255.0
        img = np.expand_dims(img, axis=0)

        # SAME MODEL INFERENCE
        prediction = model.predict(img, verbose=0)
        index = np.argmax(prediction)
        predicted_class = class_names[index]
        confidence = float(np.max(prediction)) * 100

        # SAME CLASS-BASED INDICATOR MAPPING
        if predicted_class == "Healthy":
            severity = "Low"
            result_color = "#2d7a45"
            result_background = "#edf7ed"
            result_icon = "✓"
        elif predicted_class == "Early Blight":
            severity = "Medium"
            result_color = "#9a6a13"
            result_background = "#fff7e7"
            result_icon = "!"
        else:
            severity = "High"
            result_color = "#a33b32"
            result_background = "#fff0ed"
            result_icon = "!"

        with col2:
            st.markdown(f"""
            <div class="result-card">
                <div class="eyebrow">AI prediction result</div>
                <div style="
                    margin-top: 13px;
                    padding: 18px;
                    border-radius: 15px;
                    background: {result_background};
                    border: 1px solid {result_color}30;
                ">
                    <div style="font-size: .8rem; color: {result_color}; font-weight: 800;">
                        {result_icon} MODEL PREDICTION
                    </div>
                    <div class="prediction-title" style="color: {result_color};">
                        {predicted_class}
                    </div>
                    <div style="color: #647568; font-size: .9rem;">
                        Prediction confidence: <b>{confidence:.2f}%</b>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.write("")
            st.progress(int(confidence))

            if confidence >= 85:
                st.success("High confidence prediction")
            elif confidence >= 70:
                st.warning("Moderate confidence prediction")
            else:
                st.error("Low confidence — consider uploading a clearer image.")

            st.markdown(f"""
            <div class="info-card" style="margin-top: 14px;">
                <div class="eyebrow">Class-based indicator</div>
                <div style="font-size: 1.25rem; font-weight: 800; color: {result_color}; margin-top: 7px;">
                    {severity}
                </div>
                <div style="font-size: .82rem; color: #748477; margin-top: 4px;">
                    This is the existing class-based display category, not a separate
                    measurement of disease severity from the leaf image.
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.markdown('<div class="section-heading">Recommended actions</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-subtitle">The existing guidance associated with the predicted class.</div>',
            unsafe_allow_html=True
        )

        if predicted_class == "Healthy":
            st.info("""
            **Healthy plant**
            - Continue monitoring.
            - Maintain irrigation.
            - Keep the field clean.
            """)
        elif predicted_class == "Early Blight":
            st.warning("""
            **Early Blight management**
            - Remove infected leaves.
            - Improve air circulation.
            - Apply a suitable fungicide according to its approved label and local agricultural guidance.
            - Monitor nearby plants.
            """)
        else:
            st.error("""
            **Late Blight management**
            - Remove infected plants where appropriate.
            - Follow local agricultural guidance for disease management and approved crop-protection products.
            - Check surrounding crops.
            """)

        st.write("")
        st.markdown('<div class="section-heading">AI analysis summary</div>', unsafe_allow_html=True)
        s1, s2, s3 = st.columns(3)

        with s1:
            st.metric("Predicted class", predicted_class)

        with s2:
            st.metric("Prediction confidence", f"{confidence:.2f}%")

        with s3:
            st.metric("Analysis status", "Completed")


# ==============================
# DISEASE GUIDE PAGE — UI REDESIGN
# Existing guide content retained
# ==============================

elif page == "📚 Disease Guide":

    st.markdown('<div class="brand-kicker">Crop health knowledge</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading" style="font-size:2rem;">Potato Disease Guide</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Learn about the three classes covered by the PotatoGuard AI demonstration.</div>',
        unsafe_allow_html=True
    )

    d1, d2, d3 = st.columns(3, gap="medium")

    with d1:
        st.markdown("""
        <div class="disease-card">
            <span class="disease-tag" style="background:#fff1dc;color:#9a6410;">DISEASE CLASS 01</span>
            <h3 style="margin-top:12px;">🟠 Early Blight</h3>
            <hr class="soft-divider">
            <b>Symptoms</b>
            <ul>
                <li>Brown circular spots on leaves</li>
                <li>Yellowing around infected area</li>
                <li>Leaf dropping</li>
            </ul>
            <b>Causes</b>
            <ul>
                <li>Alternaria fungus</li>
                <li>Warm humid conditions</li>
                <li>Poor field management</li>
            </ul>
            <b>Prevention</b>
            <ul>
                <li>Crop rotation</li>
                <li>Remove infected leaves</li>
                <li>Maintain plant spacing</li>
            </ul>
            <b>Treatment</b>
            <ul>
                <li>Apply recommended fungicide</li>
                <li>Improve air circulation</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with d2:
        st.markdown("""
        <div class="disease-card">
            <span class="disease-tag" style="background:#fdebea;color:#a33b32;">DISEASE CLASS 02</span>
            <h3 style="margin-top:12px;">🔴 Late Blight</h3>
            <hr class="soft-divider">
            <b>Symptoms</b>
            <ul>
                <li>Dark brown patches</li>
                <li>Water-soaked lesions</li>
                <li>Fast disease spreading</li>
            </ul>
            <b>Causes</b>
            <ul>
                <li>Phytophthora infestans</li>
                <li>High humidity</li>
                <li>Excess moisture</li>
            </ul>
            <b>Prevention</b>
            <ul>
                <li>Healthy seed selection</li>
                <li>Proper drainage</li>
                <li>Regular monitoring</li>
            </ul>
            <b>Treatment</b>
            <ul>
                <li>Immediate crop-management response</li>
                <li>Remove infected plants</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with d3:
        st.markdown("""
        <div class="disease-card">
            <span class="disease-tag" style="background:#e9f5e8;color:#2d7a45;">DISEASE CLASS 03</span>
            <h3 style="margin-top:12px;">🟢 Healthy Potato Plant</h3>
            <hr class="soft-divider">
            <b>Indicators</b>
            <ul>
                <li>Green leaves</li>
                <li>No visible spots</li>
                <li>Strong growth</li>
            </ul>
            <b>Best practices</b>
            <ul>
                <li>Balanced fertilizer</li>
                <li>Proper irrigation</li>
                <li>Regular inspection</li>
            </ul>
            <div style="margin-top: 18px; padding: 13px; border-radius: 12px; background: #edf7ed; color: #356c42;">
                Continue routine crop monitoring and good field-management practices.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="info-card">
        <div class="eyebrow">Important note</div>
        <p style="margin: 7px 0 0 0;">
            This guide is general educational information. Leaf symptoms can overlap,
            and an image-based model prediction should not be treated as a definitive
            field diagnosis. Follow qualified local agricultural advice for treatment.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# ABOUT PAGE — UI REDESIGN
# Existing project information retained
# ==============================

elif page == "ℹ️ About":

    st.markdown('<div class="brand-kicker">About the project</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading" style="font-size:2rem;">SmartFarm PotatoGuard AI</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">An AI-based potato leaf disease classification demonstration.</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero" style="padding: 30px 34px;">
        <div class="brand-kicker">Project overview</div>
        <h1 style="font-size:2rem;">AI for healthier potato crops</h1>
        <p>
            SmartFarm PotatoGuard AI is an AI-based agricultural system designed
            to classify potato leaf images using deep learning and computer vision.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    a1, a2 = st.columns(2, gap="large")

    with a1:
        st.markdown("""
        <div class="about-card">
            <div class="eyebrow">Model and technology</div>
            <h3 style="margin-top:8px;">🧠 Technical foundation</h3>
            <ul>
                <li>MobileNetV2 transfer-learning backbone</li>
                <li>Convolutional neural network classification</li>
                <li>Image resizing and preprocessing</li>
                <li>Three-class prediction output</li>
                <li>Prediction confidence display</li>
                <li>TensorFlow and Keras</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with a2:
        st.markdown("""
        <div class="about-card">
            <div class="eyebrow">Application capabilities</div>
            <h3 style="margin-top:8px;">🌱 What the demo provides</h3>
            <ul>
                <li>Potato leaf image upload</li>
                <li>AI-based class prediction</li>
                <li>Confidence score visualization</li>
                <li>Disease information and guidance</li>
                <li>Farmer-friendly Streamlit interface</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="info-card">
        <div class="eyebrow">Scope and limitation</div>
        <p style="margin: 7px 0 0 0;">
            This application is a demonstration of image-based potato leaf
            classification. It is not a substitute for professional agricultural
            diagnosis or field inspection.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# FOOTER — SAME APP, UPDATED STYLE
# ==============================

st.markdown("""
<div class="footer">
    <div style="font-size:1.05rem; font-weight:800; color:#315c3d;">
        🌱 SmartFarm PotatoGuard AI
    </div>
    <div style="margin-top:5px;">
        Intelligent Potato Disease Detection · Powered by Deep Learning & Computer Vision
    </div>
    <div style="margin-top:9px; font-size:.76rem;">
        © 2026 Smart Agriculture Initiative
    </div>
</div>
""", unsafe_allow_html=True)
