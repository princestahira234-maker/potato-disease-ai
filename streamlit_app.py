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
# CSS DESIGN - UI ONLY
# ==============================

st.markdown("""
<style>

:root {
    --green-dark: #123b25;
    --green-deep: #14532d;
    --green: #238636;
    --green-light: #eaf6ed;
    --green-soft: #f2f8f3;
    --text: #172b1d;
    --muted: #647568;
    --surface: #ffffff;
    --page: #f4f8f4;
    --border: #e1ebe2;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--page);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(244, 248, 244, 0.95);
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ==============================
   SIDEBAR
============================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #123b25 0%,
        #14532d 100%
    );
}

[data-testid="stSidebar"] * {
    color: #f4fff6;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 0.65rem 0.7rem;
    border-radius: 10px;
    font-weight: 600;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(255,255,255,0.12);
}

.sidebar-brand {
    text-align: center;
    padding: 1.3rem 0.7rem;
    margin-bottom: 1.3rem;
    border-bottom: 1px solid rgba(255,255,255,0.18);
}

.sidebar-logo {
    font-size: 2.7rem;
    margin-bottom: 0.3rem;
}

.sidebar-brand h2 {
    color: white;
    font-size: 1.35rem;
    font-weight: 800;
    margin: 0;
}

.sidebar-brand p {
    color: #ccebd2;
    font-size: 0.86rem;
    margin-top: 0.4rem;
}

/* ==============================
   HERO
============================== */

.hero {
    background: linear-gradient(
        125deg,
        #123b25 0%,
        #238636 58%,
        #48a868 100%
    );
    padding: 3.7rem 2rem;
    border-radius: 24px;
    color: white;
    text-align: center;
    box-shadow: 0 12px 30px rgba(20,83,45,0.16);
    margin-bottom: 1.6rem;
    position: relative;
    overflow: hidden;
}

.hero-label {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    padding: 0.4rem 1rem;
    border-radius: 30px;
    font-size: 0.83rem;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 1.1rem;
    color: white;
}

.title {
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 850;
    line-height: 1.2;
    letter-spacing: -0.7px;
    color: white;
}

.hero p {
    color: #e8f5e9;
    font-size: 1.08rem;
    margin-top: 1rem;
    line-height: 1.7;
}

/* ==============================
   SECTION HEADINGS
============================== */

.section-title {
    color: var(--green-dark);
    font-size: 1.8rem;
    font-weight: 800;
    margin: 0.6rem 0 0.5rem 0;
}

.section-subtitle {
    color: var(--muted);
    font-size: 0.98rem;
    margin-bottom: 1.3rem;
    line-height: 1.6;
}

/* ==============================
   CARDS
============================== */

.card {
    background: var(--surface);
    padding: 1.6rem;
    border: 1px solid var(--border);
    border-radius: 18px;
    box-shadow: 0 5px 18px rgba(20,55,30,0.055);
    color: var(--text);
    line-height: 1.75;
    margin-bottom: 0.7rem;
}

.feature-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 17px;
    padding: 1.4rem;
    min-height: 155px;
    box-shadow: 0 4px 15px rgba(20,55,30,0.045);
}

.feature-icon {
    font-size: 1.9rem;
    margin-bottom: 0.6rem;
}

.feature-card h4 {
    color: var(--green-dark);
    font-size: 1.05rem;
    font-weight: 750;
    margin: 0 0 0.45rem 0;
}

.feature-card p {
    color: var(--muted);
    font-size: 0.9rem;
    line-height: 1.55;
    margin: 0;
}

/* ==============================
   METRICS
============================== */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.15rem 1.1rem;
    box-shadow: 0 4px 14px rgba(20,55,30,0.045);
}

[data-testid="stMetricLabel"] {
    color: var(--muted);
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--green-dark);
    font-weight: 800;
}

/* ==============================
   DETECTION
============================== */

.upload-heading {
    color: var(--green-dark);
    font-size: 1.05rem;
    font-weight: 750;
    padding: 0.7rem 0;
    border-bottom: 2px solid #e5efe6;
    margin-bottom: 1rem;
}

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #8ab99a;
    border-radius: 16px;
    padding: 1rem;
}

[data-testid="stImage"] {
    border-radius: 15px;
    overflow: hidden;
}

.result-heading {
    color: var(--green-dark);
    font-size: 1.05rem;
    font-weight: 750;
    padding: 0.7rem 0;
    border-bottom: 2px solid #e5efe6;
    margin-bottom: 1rem;
}

/* ==============================
   DISEASE GUIDE
============================== */

.disease-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 1.7rem;
    box-shadow: 0 5px 18px rgba(20,55,30,0.05);
    margin-bottom: 1rem;
    min-height: 100%;
}

.disease-card h3 {
    color: var(--green-dark);
    font-size: 1.35rem;
    font-weight: 800;
    margin-top: 0;
}

.disease-card h4 {
    color: #28623b;
    font-size: 1rem;
    margin-top: 1.1rem;
    margin-bottom: 0.4rem;
}

.disease-card p {
    color: var(--muted);
    line-height: 1.8;
    margin-bottom: 0.5rem;
}

.disease-tag {
    display: inline-block;
    background: var(--green-light);
    color: var(--green-dark);
    padding: 0.35rem 0.8rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 700;
    margin-bottom: 0.9rem;
}

/* ==============================
   ABOUT
============================== */

.about-highlight {
    background: linear-gradient(
        120deg,
        #eaf6ed,
        #f7fbf7
    );
    border: 1px solid #d8eadb;
    border-radius: 18px;
    padding: 1.7rem;
    margin-bottom: 1rem;
}

.about-highlight h3 {
    color: var(--green-dark);
    font-size: 1.35rem;
    font-weight: 800;
}

.about-highlight p {
    color: #425b48;
    line-height: 1.8;
}

/* ==============================
   BUTTONS & ALERTS
============================== */

.stButton > button {
    background: var(--green);
    color: white;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover {
    background: var(--green-dark);
    color: white;
    border: 0;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #dce8de;
}

/* ==============================
   FOOTER
============================== */

.footer {
    text-align: center;
    padding: 1.8rem 1rem;
    margin-top: 3rem;
    border-top: 1px solid #dce8de;
    color: #647568;
}

.footer h3 {
    color: var(--green-dark);
    font-size: 1.15rem;
    font-weight: 800;
    margin-bottom: 0.5rem;
}

.footer p {
    font-size: 0.88rem;
    line-height: 1.8;
    margin: 0;
}

/* ==============================
   RESPONSIVE
============================== */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 1rem 2rem 1rem;
    }

    .hero {
        padding: 2.5rem 1rem;
        border-radius: 18px;
    }

    .title {
        font-size: 2rem;
    }

    .card,
    .disease-card {
        padding: 1.2rem;
    }

    .section-title {
        font-size: 1.45rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==============================
# LOAD MODEL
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

    <div class="sidebar-logo">🌾</div>

    <h2>SmartFarm</h2>

    <p>PotatoGuard AI</p>

</div>
""", unsafe_allow_html=True)


st.sidebar.markdown(
    "**Navigation**"
)


page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🔍 Detection",
        "📚 Disease Guide",
        "ℹ️ About"
    ],
    label_visibility="collapsed"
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

        <div class="title">
            🌾 SmartFarm PotatoGuard AI
        </div>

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

        st.metric(
            "Disease Classes",
            "3"
        )


    with c2:

        st.metric(
            "AI Model",
            "CNN"
        )


    with c3:

        st.metric(
            "Image Size",
            "224x224"
        )


    with c4:

        st.metric(
            "Status",
            "Active"
        )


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

        <h4 style="color:#14532d; margin-top:0;">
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


        # IMAGE DISPLAY

        with col1:

            st.markdown(
                '<div class="upload-heading">📷 Uploaded Leaf Image</div>',
                unsafe_allow_html=True
            )


            st.image(
                image,
                use_container_width=True
            )


        # MODEL PREDICTION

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


        # RESULT DISPLAY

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

                st.success(
                    severity
                )


            elif severity == "Medium":

                st.warning(
                    severity
                )


            else:

                st.error(
                    severity
                )


        # RECOMMENDATIONS

        st.write("")


        st.markdown(
            '<h2 class="section-title">🌱 Recommended Actions</h2>',
            unsafe_allow_html=True
        )


        if predicted_class == "Healthy":

            st.info(
            """
            ✅ Plant is healthy.

            • Continue monitoring

            • Maintain irrigation

            • Keep field clean
            """
            )


        elif predicted_class == "Early Blight":

            st.warning(
            """
            ⚠️ Early Blight Management:

            • Remove infected leaves

            • Improve air circulation

            • Apply suitable fungicide

            • Monitor nearby plants
            """
            )


        else:

            st.error(
            """
            🚨 Late Blight Management:

            • Remove infected plants

            • Apply fungicide quickly

            • Check surrounding crops
            """
            )


        # SUMMARY

        st.write("")


        st.markdown(
            '<h2 class="section-title">📋 AI Analysis Summary</h2>',
            unsafe_allow_html=True
        )


        s1, s2, s3 = st.columns(3)


        with s1:

            st.metric(
                "Disease",
                predicted_class
            )


        with s2:

            st.metric(
                "Accuracy",
                f"{confidence:.1f}%"
            )


        with s3:

            st.metric(
                "Status",
                "Completed"
            )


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


    st.markdown(
        '<h2 class="section-title">🤖 Technology Stack</h2>',
        unsafe_allow_html=True
    )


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


    st.markdown(
        '<h2 class="section-title">🚀 Key Benefits</h2>',
        unsafe_allow_html=True
    )


    st.markdown("""
    <div class="card">

        ✅ Early disease detection support<br><br>

        ✅ AI-based image classification<br><br>

        ✅ Confidence score analysis<br><br>

        ✅ Disease management guidance<br><br>

        ✅ Farmer-friendly interface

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
