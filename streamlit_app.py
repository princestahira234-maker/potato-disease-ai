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

/* SmartFarm PotatoGuard AI */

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
    background: rgba(244, 248, 244, 0.92);
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #123b25;
}

[data-testid="stSidebar"] * {
    color: #f4fff6;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 0.45rem 0.2rem;
    border-radius: 8px;
}

/* Hero */

.hero {
    background: linear-gradient(
        125deg,
        #123b25 0%,
        #238636 58%,
        #48a868 100%
    );

    padding: 3.2rem 2rem;
    border-radius: 24px;
    color: #ffffff;
    text-align: center;

    box-shadow: 0 12px 30px rgba(20, 83, 45, 0.16);
    margin-bottom: 1.2rem;
}

.hero p {
    color: #e8f5e9;
    font-size: 1.08rem;
    margin-top: 0.8rem;
}

.title {
    font-size: clamp(2rem, 4vw, 2.8rem);
    font-weight: 800;
    line-height: 1.2;
    letter-spacing: -0.5px;
}

/* Cards */

.card {
    background: var(--surface);
    padding: 1.5rem;
    border: 1px solid #e1ebe2;
    border-radius: 18px;

    box-shadow: 0 5px 18px rgba(20, 55, 30, 0.06);

    color: var(--text);
    line-height: 1.7;
}

/* Section headings */

.section-title {
    color: var(--green-dark);
    font-size: 1.8rem;
    font-weight: 800;
    margin: 0.4rem 0 1rem 0;
}

/* Metrics */

.metric-card {
    background: var(--surface);
    padding: 1.25rem;
    border: 1px solid #e1ebe2;
    border-radius: 16px;
    text-align: center;
}

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e1ebe2;
    border-radius: 16px;
    padding: 1rem 1.1rem;

    box-shadow: 0 4px 14px rgba(20, 55, 30, 0.045);
}

[data-testid="stMetricLabel"] {
    color: var(--muted);
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: var(--green-dark);
    font-weight: 800;
}

/* Image uploader */

[data-testid="stFileUploader"] {
    background: #ffffff;
    border: 1px dashed #8ab99a;
    border-radius: 16px;
    padding: 1rem;
}

/* Buttons */

.stButton > button {
    background: var(--green);
    color: #ffffff;
    border: 0;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover {
    background: var(--green-dark);
    color: #ffffff;
    border: 0;
}

/* Alerts */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Divider */

hr {
    border-color: #dce8de;
}

/* Responsive design */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 1rem 2rem 1rem;
    }

    .hero {
        padding: 2.2rem 1rem;
        border-radius: 18px;
    }

    .card {
        padding: 1.1rem;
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
    """, unsafe_allow_html=True)


    st.write("")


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
