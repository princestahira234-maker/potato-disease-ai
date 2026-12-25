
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
# CSS DESIGN - VISUAL ONLY
# ==============================

st.markdown("""
<style>

/* GLOBAL CANVAS */
:root {
    --sf-forest: #063b27;
    --sf-forest-2: #0b5134;
    --sf-green: #168344;
    --sf-green-bright: #20a653;
    --sf-green-soft: #eaf6ee;
    --sf-lime: #d7f3a5;
    --sf-ink: #14251c;
    --sf-muted: #64756b;
    --sf-border: #e2ebe5;
    --sf-page: #f4f8f5;
    --sf-white: #ffffff;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--sf-page);
    color: var(--sf-ink);
}

[data-testid="stHeader"] {
    background: rgba(244, 248, 245, 0.92);
}

.block-container {
    max-width: 1440px;
    padding: 2rem 2.4rem 3rem 2.4rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #062f20 0%,
        #08452d 58%,
        #063521 100%
    );
    border-right: 1px solid rgba(255,255,255,0.08);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.4rem;
}

[data-testid="stSidebar"] * {
    color: #f4fff7;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #ffffff !important;
    font-weight: 800;
    letter-spacing: -0.4px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #cfe7d7;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
    gap: 0.42rem;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 0.68rem 0.8rem;
    transition: all 160ms ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.13);
    border-color: rgba(190,239,205,0.28);
}

[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] label p {
    color: #f4fff7 !important;
    font-weight: 650;
}

[data-testid="stSidebar"] [data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.18);
}

/* TYPOGRAPHY */
h1, h2, h3, h4 {
    letter-spacing: -0.55px;
}

p, li {
    line-height: 1.75;
}

.section-title {
    color: var(--sf-forest);
    font-size: clamp(1.55rem, 2.2vw, 2rem);
    font-weight: 800;
    letter-spacing: -0.7px;
    margin: 0.35rem 0 0.55rem 0;
}

[data-testid="stMarkdownContainer"] h2 {
    color: var(--sf-forest);
    font-weight: 800;
}

[data-testid="stMarkdownContainer"] h3 {
    color: var(--sf-forest-2);
    font-weight: 750;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #52645a;
}

/* HERO SECTION */
.hero {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(
            circle at 86% 18%,
            rgba(215,243,165,0.20),
            transparent 25%
        ),
        linear-gradient(
            120deg,
            #063b27 0%,
            #0c693d 58%,
            #26964c 100%
        );
    padding: clamp(2.2rem, 5vw, 4.1rem)
             clamp(1.5rem, 4vw, 3.6rem);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 25px;
    color: #ffffff;
    text-align: center;
    box-shadow: 0 18px 42px rgba(7, 66, 39, 0.17);
}

.hero .title {
    color: #ffffff;
    font-size: clamp(2rem, 4vw, 3rem);
    line-height: 1.15;
    font-weight: 850;
    letter-spacing: -1.3px;
}

.hero p {
    color: #e2f5e8;
    font-size: 1.05rem;
    font-weight: 550;
    margin: 0.85rem 0 0 0;
}

/* GENERAL CARDS */
.card {
    background: var(--sf-white);
    padding: 1.55rem;
    border: 1px solid var(--sf-border);
    border-radius: 19px;
    box-shadow: 0 8px 24px rgba(17, 55, 34, 0.055);
    color: var(--sf-ink);
    line-height: 1.75;
    margin: 0.4rem 0 1rem 0;
}

.card h2,
.card h3,
.card h4 {
    color: var(--sf-forest);
    margin-top: 0.35rem;
}

.card p,
.card li {
    color: #52645a;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid var(--sf-border);
    border-radius: 17px;
    padding: 1.15rem 1.25rem;
    box-shadow: 0 7px 20px rgba(17, 55, 34, 0.05);
    min-height: 112px;
}

[data-testid="stMetricLabel"] {
    color: var(--sf-muted);
    font-size: 0.88rem;
    font-weight: 650;
}

[data-testid="stMetricValue"] {
    color: var(--sf-forest);
    font-size: 1.8rem;
    font-weight: 820;
}

/* DETECTION WORKSPACE */
[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1.5px dashed #8fc5a0;
    border-radius: 17px;
    padding: 1rem;
    box-shadow: 0 5px 16px rgba(17, 55, 34, 0.035);
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--sf-green);
    background: #fbfefc;
}

[data-testid="stImage"] {
    border-radius: 15px;
    overflow: hidden;
}

[data-testid="stProgress"] > div > div {
    background: linear-gradient(
        90deg,
        #168344,
        #39b765
    );
    border-radius: 99px;
}

[data-testid="stAlert"] {
    border-radius: 13px;
    border-width: 1px;
}

/* BUTTONS AND INPUTS */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        120deg,
        #08713d,
        #19a04e
    );
    color: #ffffff;
    border: 0;
    border-radius: 11px;
    padding: 0.55rem 1.15rem;
    font-weight: 750;
    box-shadow: 0 5px 13px rgba(12, 111, 57, 0.15);
    transition: all 160ms ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(
        120deg,
        #065b32,
        #128541
    );
    color: #ffffff;
    border: 0;
    transform: translateY(-1px);
}

[data-testid="stTextInput"] input,
[data-testid="stSelectbox"] > div,
[data-testid="stTextArea"] textarea {
    border-radius: 10px;
}

/* FOOTER */
[data-testid="stMarkdownContainer"] hr {
    border-color: var(--sf-border);
}

.footer {
    text-align: center;
    padding: 1.7rem 1rem;
    margin-top: 3rem;
    border-top: 1px solid var(--sf-border);
    color: var(--sf-muted);
}

/* RESPONSIVE */
@media (max-width: 900px) {
    .block-container {
        padding: 1.35rem 1.1rem 2.5rem 1.1rem;
    }

    .hero {
        padding: 2.1rem 1.25rem;
        border-radius: 19px;
    }

    .card {
        padding: 1.2rem;
    }

    [data-testid="stMetric"] {
        padding: 0.9rem;
        min-height: 96px;
    }
}

@media (max-width: 600px) {
    .block-container {
        padding: 1rem 0.8rem 2rem 0.8rem;
    }

    .hero .title {
        font-size: 1.8rem;
    }

    .hero p {
        font-size: 0.92rem;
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

st.sidebar.title("🌾 SmartFarm")

st.sidebar.write(
    "PotatoGuard AI"
)


page = st.sidebar.radio(

    "Navigation",

    [
        "🏠 Home",
        "🔍 Detection",
        "📚 Disease Guide",
        "ℹ️ About"
    ]

)


# ==============================
# HOME PAGE
# ==============================

if page == "🏠 Home":

    st.markdown("""
    <div class="hero">

    <div class="title">
    🌾 SmartFarm PotatoGuard AI
    </div>

    <p>
    Intelligent Potato Disease Detection
    using Deep Learning
    </p>

    </div>

    """,
    unsafe_allow_html=True
    )

    st.write("")

    c1,c2,c3,c4 = st.columns(4)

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
    """
    <div class="card">

    ## 🚀 Features

    ✅ Early Disease Detection

    ✅ AI Based Prediction

    ✅ Confidence Score

    ✅ Disease Management Guide

    ✅ Farmer Friendly System

    </div>

    """,
    unsafe_allow_html=True
    )


# ==============================
# DETECTION PAGE
# ==============================

elif page == "🔍 Detection":

    st.markdown(
    """
    <h2 class="section-title">
    🔍 AI Disease Detection
    </h2>
    """,
    unsafe_allow_html=True
    )

    st.markdown(
    """
    <div class="card">

    Upload potato leaf image and AI model
    will detect disease automatically.

    </div>
    """,
    unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(

        "📤 Upload Potato Leaf Image",

        type=[
            "jpg",
            "jpeg",
            "png"
        ]

    )

    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        ).convert("RGB")

        col1,col2 = st.columns(2)

        # IMAGE DISPLAY

        with col1:

            st.markdown(
            """
            <div class="card">

            📷 Uploaded Image

            </div>
            """,
            unsafe_allow_html=True
            )

            st.image(
                image,
                use_container_width=True
            )


        # MODEL PREPROCESSING - UNCHANGED

        img = image.resize(
            (224,224)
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


        # RESULT DISPLAY

        with col2:

            st.markdown(
            """
            <div class="card">

            🤖 AI Prediction Result

            </div>
            """,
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
        """
        <h2 class="section-title">
        🌱 Recommended Actions
        </h2>
        """,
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
        """
        <h2 class="section-title">
        📋 AI Analysis Summary
        </h2>
        """,
        unsafe_allow_html=True
        )

        s1,s2,s3 = st.columns(3)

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
    """
    <h2 class="section-title">
    📚 Potato Disease Guide
    </h2>
    """,
    unsafe_allow_html=True
    )

    st.markdown(
    """
    <div class="card">

    ## 🟠 Early Blight

    ### Symptoms

    • Brown circular spots on leaves

    • Yellowing around infected area

    • Leaf dropping

    ### Causes

    • Alternaria fungus

    • Warm humid conditions

    • Poor field management

    ### Prevention

    • Crop rotation

    • Remove infected leaves

    • Maintain plant spacing

    ### Treatment

    • Apply recommended fungicide

    • Improve air circulation

    </div>

    """,
    unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
    """
    <div class="card">

    ## 🔴 Late Blight

    ### Symptoms

    • Dark brown patches

    • Water soaked lesions

    • Fast disease spreading

    ### Causes

    • Phytophthora infestans

    • High humidity

    • Excess moisture

    ### Prevention

    • Healthy seed selection

    • Proper drainage

    • Regular monitoring

    ### Treatment

    • Immediate fungicide application

    • Remove infected plants

    </div>

    """,
    unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
    """
    <div class="card">

    ## 🟢 Healthy Potato Plant

    ### Indicators

    • Green leaves

    • No spots

    • Strong growth

    ### Best Practices

    • Balanced fertilizer

    • Proper irrigation

    • Regular inspection

    </div>

    """,
    unsafe_allow_html=True
    )


# ==============================
# ABOUT PAGE
# ==============================

elif page == "ℹ️ About":

    st.markdown(
    """
    <h2 class="section-title">
    ℹ️ About SmartFarm PotatoGuard AI
    </h2>

    """,
    unsafe_allow_html=True
    )

    st.markdown(
    """
    <div class="card">

    ## 🌾 Project Overview

    SmartFarm PotatoGuard AI is an AI based
    agriculture system designed to detect
    potato leaf diseases using Deep Learning
    and Computer Vision.

    ## 🤖 Technology

    The system uses:

    • Convolutional Neural Network (CNN)

    • Image Processing

    • Deep Learning Classification

    • Confidence Score Analysis

    ## 🚀 Benefits

    ✅ Early disease detection

    ✅ Reduced crop loss

    ✅ Faster decisions

    ✅ Farmer friendly interface

    </div>

    """,
    unsafe_allow_html=True
    )


# ==============================
# FOOTER
# ==============================

st.write("")

st.markdown(
"""
<div style="
text-align:center;
color:#6b7280;
margin-top:50px;
">

<hr>

<h4>
🌾 SmartFarm PotatoGuard AI
</h4>

Intelligent Potato Disease Detection System

<br>

Powered by Deep Learning & Computer Vision

<br><br>

© 2026 Smart Agriculture Initiative

</div>

""",
unsafe_allow_html=True
)
