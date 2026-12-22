import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image


# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="SmartFarm PotatoGuard AI",
    page_icon="🌾",
    layout="wide"
)


# ==============================
# CSS DESIGN
# ==============================

st.markdown("""
<style>

:root {
    --green-dark: #14532d;
    --green: #238636;
    --green-light: #eaf6ed;
    --text: #172b1d;
    --muted: #647568;
    --surface: #ffffff;
    --page: #f4f8f4;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--page);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(244,248,244,0.92);
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #123b25;
}

[data-testid="stSidebar"] * {
    color: #f4fff6;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 0.55rem;
    border-radius: 9px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255,255,255,0.12);
}

/* HERO */

.hero {
    background: linear-gradient(125deg,#123b25,#238636,#48a868);
    padding: 55px 25px;
    border-radius: 24px;
    color: white;
    text-align: center;
    box-shadow: 0 12px 30px rgba(20,83,45,0.16);
    margin-bottom: 25px;
}

.hero-label {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    padding: 8px 18px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 15px;
    color: white;
}

.hero h1 {
    color: white !important;
    font-size: clamp(28px,4vw,43px);
    font-weight: 800;
    margin: 8px 0;
}

.hero p {
    color: #e8f5e9 !important;
    font-size: 17px;
    line-height: 1.7;
    margin-top: 12px;
}

/* SECTION HEADINGS */

.section-title {
    color: #14532d;
    font-size: 1.8rem;
    font-weight: 800;
    margin: 0.5rem 0;
}

.section-subtitle {
    color: #647568;
    font-size: 0.95rem;
    margin-bottom: 1.2rem;
}

/* CARDS */

.card {
    background: white;
    padding: 1.5rem;
    border: 1px solid #e1ebe2;
    border-radius: 18px;
    box-shadow: 0 5px 18px rgba(20,55,30,0.05);
    color: #172b1d;
    line-height: 1.7;
    margin-bottom: 12px;
}

.feature-card {
    background: white;
    border: 1px solid #e1ebe2;
    border-radius: 17px;
    padding: 22px;
    min-height: 155px;
    box-shadow: 0 4px 15px rgba(20,55,30,0.045);
}

.feature-icon {
    font-size: 30px;
    margin-bottom: 10px;
}

.feature-card h4 {
    color: #14532d;
    font-size: 17px;
    font-weight: 750;
    margin: 0 0 8px 0;
}

.feature-card p {
    color: #647568;
    font-size: 14px;
    line-height: 1.6;
    margin: 0;
}

/* METRICS */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e1ebe2;
    border-radius: 16px;
    padding: 1rem;
    box-shadow: 0 4px 14px rgba(20,55,30,0.045);
}

[data-testid="stMetricLabel"] {
    color: #647568;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #14532d;
    font-weight: 800;
}

/* UPLOADER */

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #8ab99a;
    border-radius: 16px;
    padding: 1rem;
}

/* DETECTION */

.upload-heading,
.result-heading {
    color: #14532d;
    font-size: 17px;
    font-weight: 750;
    padding: 12px 0;
    border-bottom: 2px solid #e5efe6;
    margin-bottom: 15px;
}

/* DISEASE GUIDE */

.disease-card {
    background: white;
    border: 1px solid #e1ebe2;
    border-radius: 18px;
    padding: 25px;
    box-shadow: 0 5px 18px rgba(20,55,30,0.05);
    margin-bottom: 15px;
}

.disease-card h3 {
    color: #14532d;
    font-size: 22px;
    font-weight: 800;
}

.disease-card h4 {
    color: #28623b;
    font-size: 16px;
    margin-top: 18px;
}

.disease-card p {
    color: #647568;
    line-height: 1.8;
}

.disease-tag {
    display: inline-block;
    background: #eaf6ed;
    color: #14532d;
    padding: 6px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

/* ABOUT */

.about-highlight {
    background: linear-gradient(120deg,#eaf6ed,#f7fbf7);
    border: 1px solid #d8eadb;
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 20px;
}

.about-highlight h3 {
    color: #14532d;
    font-size: 22px;
}

.about-highlight p {
    color: #425b48;
    line-height: 1.8;
}

/* ALERTS AND BUTTONS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

.stButton > button {
    background: #238636;
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover {
    background: #14532d;
    color: white;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px 10px;
    margin-top: 40px;
    border-top: 1px solid #dce8de;
    color: #647568;
}

.footer h3 {
    color: #14532d;
    font-size: 19px;
    font-weight: 800;
}

.footer p {
    font-size: 14px;
    line-height: 1.8;
}

/* RESPONSIVE */

@media (max-width:768px) {

    .block-container {
        padding: 1rem 1rem 2rem 1rem;
    }

    .hero {
        padding: 35px 15px;
        border-radius: 18px;
    }

    .card,
    .disease-card {
        padding: 18px;
    }

    .section-title {
        font-size: 1.45rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==============================
# LOAD MODEL - UNCHANGED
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
<div style="
    text-align:center;
    padding:25px 10px;
    border-bottom:1px solid rgba(255,255,255,0.2);
    margin-bottom:20px;
">

    <div style="font-size:42px;">🌾</div>

    <h2 style="
        color:white;
        font-size:23px;
        margin:5px 0;
    ">SmartFarm</h2>

    <p style="
        color:#ccebd2;
        font-size:14px;
        margin:0;
    ">PotatoGuard AI</p>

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


st.sidebar.markdown("---")

st.sidebar.caption(
    "AI-powered agriculture intelligence"
)


# ==============================
# HOME PAGE
# ==============================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <div class="hero-label">
            AI-POWERED AGRICULTURE
        </div>

        <h1>
            🌾 SmartFarm PotatoGuard AI
        </h1>

        <p>
            Intelligent Potato Disease Detection
            <br>
            Powered by Deep Learning and Computer Vision
        </p>
    </div>
    """, unsafe_allow_html=True)


    st.markdown(
        '<h2 class="section-title">📊 System Overview</h2>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="section-subtitle">A quick overview of the AI detection system.</p>',
        unsafe_allow_html=True
    )


    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Disease Classes", "3")

    with c2:
        st.metric("AI Model", "CNN")

    with c3:
        st.metric("Image Size", "224x224")

    with c4:
        st.metric("Status", "Active")


    st.write("")


    st.markdown(
        '<h2 class="section-title">🚀 Platform Features</h2>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="section-subtitle">Smart tools designed to support potato crop health monitoring.</p>',
        unsafe_allow_html=True
    )


    f1, f2, f3 = st.columns(3)

    with f1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔬</div>
            <h4>Disease Detection</h4>
            <p>
                Analyze potato leaf images
                using a trained deep learning model.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <h4>Confidence Analysis</h4>
            <p>
                View model prediction confidence
                and disease severity information.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🌱</div>
            <h4>Management Guidance</h4>
            <p>
                Explore disease information,
                prevention tips and recommendations.
            </p>
        </div>
        """, unsafe_allow_html=True)


    st.write("")


    st.markdown("""
    <div class="card">

        <h3 style="color:#14532d;">
            🌿 How SmartFarm Works
        </h3>

        <p>
            Upload a potato leaf image, let the AI model
            analyze it, and view the predicted plant condition
            with confidence and recommended actions.
        </p>

    </div>
    """, unsafe_allow_html=True)


# ==============================
# DETECTION PAGE
# ==============================

elif page == "🔍 Detection":

    st.markdown(
        '<h2 class="section-title">🔍 AI Disease Detection</h2>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="section-subtitle">Upload a potato leaf image to analyze its health condition using our CNN model.</p>',
        unsafe_allow_html=True
    )


    st.markdown("""
    <div class="card">
        <h4 style="color:#14532d;">
            📤 Upload Your Potato Leaf
        </h4>

        <p style="color:#647568;">
            Select a clear JPG, JPEG or PNG image
            of a potato leaf for AI-based disease detection.
        </p>
    </div>
    """, unsafe_allow_html=True)


    uploaded_file = st.file_uploader(
        "Upload Potato Leaf Image",
        type=["jpg", "jpeg", "png"]
    )


    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        ).convert("RGB")


        col1, col2 = st.columns(2)


        with col1:

            st.markdown(
                '<div class="upload-heading">📷 Uploaded Leaf Image</div>',
                unsafe_allow_html=True
            )

            st.image(
                image,
                use_container_width=True
            )


        # MODEL PREPROCESSING - UNCHANGED

        img = image.resize(
            (224, 224)
        )

        img = np.array(
            img
        )

        img = img.astype(
            "float32"
        ) / 255.0

        img = np.expand_dims(
            img,
            axis=0
        )


        # MODEL PREDICTION - UNCHANGED

        prediction = model.predict(
            img,
            verbose=0
        )

        index = np.argmax(
            prediction
        )

        predicted_class = class_names[index]

        confidence = float(
            np.max(prediction)
        ) * 100


        with col2:

            st.markdown(
                '<div class="result-heading">🤖 AI Prediction Result</div>',
                unsafe_allow_html=True
            )


            if predicted_class == "Healthy":

                st.success(
                    "✅ Healthy Plant Detected"
                )

                severity = "Low"

            elif predicted_class == "Early Blight":

                st.warning(
                    "⚠️ Early Blight Detected"
                )

                severity = "Medium"

            else:

                st.error(
                    "🚨 Late Blight Detected"
                )

                severity = "High"


            st.metric(
                "Prediction",
                predicted_class
            )

            st.metric(
                "Confidence",
                f"{confidence:.2f}%"
            )

            st.progress(
                int(confidence)
            )


            if confidence >= 85:

                st.success(
                    "High Confidence Prediction"
                )

            elif confidence >= 70:

                st.warning(
                    "Moderate Confidence Prediction"
                )

            else:

                st.error(
                    "Low Confidence - Upload Clear Image"
                )


            st.write("")

            st.subheader(
                "📊 Disease Severity"
            )


            if severity == "Low":

                st.success(severity)

            elif severity == "Medium":

                st.warning(severity)

            else:

                st.error(severity)


        # RECOMMENDATIONS - UNCHANGED

        st.write("")

        st.markdown(
            '<h2 class="section-title">🌱 Recommended Actions</h2>',
            unsafe_allow_html=True
        )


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


        # SUMMARY

        st.write("")

        st.markdown(
            '<h2 class="section-title">📋 AI Analysis Summary</h2>',
            unsafe_allow_html=True
        )


        s1, s2, s3 = st.columns(3)

        with s1:
            st.metric("Disease", predicted_class)

        with s2:
            st.metric("Accuracy", f"{confidence:.1f}%")

        with s3:
            st.metric("Status", "Completed")


# ==============================
# DISEASE GUIDE PAGE
# ==============================

elif page == "📚 Disease Guide":

    st.markdown(
        '<h2 class="section-title">📚 Potato Disease Guide</h2>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="section-subtitle">Learn about common potato leaf conditions, symptoms, causes and prevention.</p>',
        unsafe_allow_html=True
    )


    st.markdown("""
    <div class="disease-card">

        <div class="disease-tag">🟠 DISEASE 01</div>

        <h3>Early Blight</h3>

        <p>
            Early blight is a common potato disease
            caused by the fungus Alternaria.
        </p>

        <h4>🔎 Symptoms</h4>

        <p>
            • Brown circular spots on leaves<br>
            • Yellowing around infected area<br>
            • Leaf dropping
        </p>

        <h4>🧬 Causes</h4>

        <p>
            • Alternaria fungus<br>
            • Warm humid conditions<br>
            • Poor field management
        </p>

        <h4>🛡️ Prevention</h4>

        <p>
            • Crop rotation<br>
            • Remove infected leaves<br>
            • Maintain plant spacing
        </p>

        <h4>💊 Treatment</h4>

        <p>
            • Apply recommended fungicide<br>
            • Improve air circulation
        </p>

    </div>
    """, unsafe_allow_html=True)


    st.markdown("""
    <div class="disease-card">

        <div class="disease-tag">🔴 DISEASE 02</div>

        <h3>Late Blight</h3>

        <p>
            Late blight is a serious potato disease
            caused by Phytophthora infestans.
        </p>

        <h4>🔎 Symptoms</h4>

        <p>
            • Dark brown patches<br>
            • Water soaked lesions<br>
            • Fast disease spreading
        </p>

        <h4>🧬 Causes</h4>

        <p>
            • Phytophthora infestans<br>
            • High humidity<br>
            • Excess moisture
        </p>

        <h4>🛡️ Prevention</h4>

        <p>
            • Healthy seed selection<br>
            • Proper drainage<br>
            • Regular monitoring
        </p>

        <h4>💊 Treatment</h4>

        <p>
            • Immediate fungicide application<br>
            • Remove infected plants
        </p>

    </div>
    """, unsafe_allow_html=True)


    st.markdown("""
    <div class="disease-card">

        <div class="disease-tag">🟢 HEALTHY CONDITION</div>

        <h3>Healthy Potato Plant</h3>

        <p>
            A healthy potato plant generally shows
            strong growth and green leaves without
            visible disease symptoms.
        </p>

        <h4>🔎 Indicators</h4>

        <p>
            • Green leaves<br>
            • No visible spots<br>
            • Strong growth
        </p>

        <h4>🌱 Best Practices</h4>

        <p>
            • Balanced fertilizer<br>
            • Proper irrigation<br>
            • Regular inspection
        </p>

    </div>
    """, unsafe_allow_html=True)


# ==============================
# ABOUT PAGE
# ==============================

elif page == "ℹ️ About":

    st.markdown(
        '<h2 class="section-title">ℹ️ About SmartFarm PotatoGuard AI</h2>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="section-subtitle">An AI-powered solution for intelligent potato crop health monitoring.</p>',
        unsafe_allow_html=True
    )


    st.markdown("""
    <div class="about-highlight">

        <h3>🌾 Project Overview</h3>

        <p>
            SmartFarm PotatoGuard AI is an AI-based
            agriculture system designed to detect
            potato leaf diseases using Deep Learning
            and Computer Vision.
            The system analyzes uploaded leaf images
            and predicts their condition using a
            Convolutional Neural Network.
        </p>

    </div>
    """, unsafe_allow_html=True)


    t1, t2 = st.columns(2)

    with t1:

        st.markdown("""
        <div class="card">

            <h3 style="color:#14532d;">
                🧠 Artificial Intelligence
            </h3>

            <p>
                • Convolutional Neural Network (CNN)<br>
                • Deep Learning Classification<br>
                • Confidence Score Analysis
            </p>

        </div>
        """, unsafe_allow_html=True)


    with t2:

        st.markdown("""
        <div class="card">

            <h3 style="color:#14532d;">
                💻 Development Tools
            </h3>

            <p>
                • Python<br>
                • TensorFlow<br>
                • NumPy<br>
                • Streamlit<br>
                • Pillow
            </p>

        </div>
        """, unsafe_allow_html=True)


    st.write("")

    st.markdown("""
    <div class="card">

        <h3 style="color:#14532d;">
            🚀 Key Benefits
        </h3>

        <p>
            ✅ Early disease detection support<br><br>
            ✅ AI-based image classification<br><br>
            ✅ Confidence score analysis<br><br>
            ✅ Disease management guidance<br><br>
            ✅ Farmer-friendly interface
        </p>

    </div>
    """, unsafe_allow_html=True)


# ==============================
# FOOTER
# ==============================

st.markdown("""
<div class="footer">

    <h3>🌾 SmartFarm PotatoGuard AI</h3>

    <p>
        Intelligent Potato Disease Detection System
        <br>
        Powered by Deep Learning & Computer Vision
        <br><br>
        © 2026 Smart Agriculture Initiative
    </p>

</div>
""", unsafe_allow_html=True)
