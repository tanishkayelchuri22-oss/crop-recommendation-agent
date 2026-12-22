import streamlit as st
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from recommendation_engine import generate_recommendation


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Crop Recommendation",
    page_icon="🌱",
    layout="wide"
)


# ============================================================
# PAGE TITLE
# ============================================================

def create_pdf_report(result, input_data):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    content = []

    def add_heading(title):
        content.append(Paragraph(title, styles["Heading2"]))
        content.append(Spacer(1, 8))

    def add_text(value):
        safe_value = escape(str(value))
        content.append(Paragraph(safe_value, styles["BodyText"]))
        content.append(Spacer(1, 5))

    content.append(Paragraph(
        "AI Crop Recommendation - Farm Analysis Report",
        styles["Title"]
    ))
    content.append(Spacer(1, 20))

    # Farmer Input Details
    add_heading("1. Farmer Input Details")

    input_table = [["Parameter", "Value"]]
    for key, value in input_data.items():
        input_table.append([str(key), str(value)])

    table = Table(input_table, colWidths=[220, 220])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 7),
    ]))
    content.append(table)
    content.append(Spacer(1, 15))

    # Crop Prediction
    add_heading("2. Crop Recommendation")

    crop = result["crop_prediction"]
    add_text("Recommended Crop: " + str(crop.get("crop", "N/A")))
    add_text("Confidence: " + str(crop.get("confidence", "N/A")))

    add_text("Top 3 Crop Recommendations:")
    for item in crop.get("top_crops", []):
        add_text(
            str(item.get("crop", "N/A")) +
            " - " + str(item.get("probability", "N/A"))
        )

    # Soil Analysis
    add_heading("3. Soil and Nutrient Analysis")

    soil = result["soil_analysis"]
    for key, value in soil.items():
        add_text(str(key) + ": " + str(value))

    # Weather Analysis
    add_heading("4. Weather Analysis")

    weather = result["weather_analysis"]
    for key, value in weather.items():
        add_text(str(key) + ": " + str(value))

    # Farming Advice
    add_heading("5. Farming Advice")

    advice = result["farming_advice"]

    for section in [
        "crop_advice",
        "soil_advice",
        "weather_advice",
        "warnings"
    ]:
        add_heading(section.replace("_", " ").title())

        items = advice.get(section, [])

        if isinstance(items, list):
            for item in items:
                add_text("- " + str(item))
        else:
            add_text(items)

    pdf.build(content)

    buffer.seek(0)
    return buffer.getvalue()


st.title("🌱 AI Crop Recommendation System")

st.write(
    "Enter your soil and environmental conditions "
    "to receive a crop recommendation."
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("Farm Information")

st.sidebar.write(
    "Enter the measured values from your farm."
)


# ============================================================
# SOIL INPUTS
# ============================================================

st.header("🌱 Soil Conditions")

col1, col2, col3, col4 = st.columns(4)


with col1:

    N = st.number_input(
        "Nitrogen (N)",
        min_value=0.0,
        max_value=300.0,
        value=90.0,
        step=1.0
    )


with col2:

    P = st.number_input(
        "Phosphorus (P)",
        min_value=0.0,
        max_value=300.0,
        value=42.0,
        step=1.0
    )


with col3:

    K = st.number_input(
        "Potassium (K)",
        min_value=0.0,
        max_value=300.0,
        value=43.0,
        step=1.0
    )


with col4:

    ph = st.number_input(
        "Soil pH",
        min_value=0.0,
        max_value=14.0,
        value=6.5,
        step=0.1
    )


# ============================================================
# WEATHER INPUTS
# ============================================================

st.header("☁ Environmental Conditions")

col1, col2, col3 = st.columns(3)


with col1:

    temperature = st.number_input(
        "Temperature (°C)",
        min_value=-20.0,
        max_value=60.0,
        value=25.0,
        step=0.1
    )


with col2:

    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=70.0,
        step=0.1
    )


with col3:

    rainfall = st.number_input(
        "Rainfall (mm)",
        min_value=0.0,
        max_value=1000.0,
        value=150.0,
        step=1.0
    )


# ============================================================
# ANALYZE BUTTON
# ============================================================

st.divider()

analyze_button = st.button(
    "🔍 Analyze Farm",
    type="primary",
    use_container_width=True
)


# ============================================================
# RUN ANALYSIS
# ============================================================

if analyze_button:

    result = generate_recommendation(
        N,
        P,
        K,
        temperature,
        humidity,
        ph,
        rainfall
    )

    # -----------------------------------------
    # Crop Prediction
    # -----------------------------------------

    crop_result = result["crop_prediction"]

    st.success(
        f"🌾 Recommended Crop: {crop_result['crop'].upper()}"
    )

    st.metric(
        "Model Confidence",
        f"{crop_result['confidence']:.2f}%"
    )

    # -----------------------------------------
    # Top 3 Crop Recommendations
    # -----------------------------------------

    st.subheader("🌾 Top 3 Crop Recommendations")

    top_crops = crop_result["top_crops"]

    col1, col2, col3 = st.columns(3)

    columns = [col1, col2, col3]

    for position, item in enumerate(top_crops):

        with columns[position]:

            st.metric(
                f"#{position + 1}",
                item["crop"].upper(),
                f"{item['probability']:.2f}%"
            )

    # -----------------------------------------
    # Soil Analysis
    # -----------------------------------------

    st.divider()

    st.subheader("🌱 Soil Analysis")

    soil = result["soil_analysis"]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Nitrogen",
            soil["nitrogen"]["status"]
        )

    with col2:
        st.metric(
            "Phosphorus",
            soil["phosphorus"]["status"]
        )

    with col3:
        st.metric(
            "Potassium",
            soil["potassium"]["status"]
        )

    with col4:
        st.metric(
            "pH",
            soil["ph"]["status"]
        )

    st.info(soil["overall"])

    # -----------------------------------------
    # Weather Analysis
    # -----------------------------------------

    st.divider()

    st.subheader("☁ Weather Analysis")

    weather = result["weather_analysis"]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Temperature",
            weather["temperature"]["status"]
        )

    with col2:
        st.metric(
            "Humidity",
            weather["humidity"]["status"]
        )

    with col3:
        st.metric(
            "Rainfall",
            weather["rainfall"]["status"]
        )

    st.info(weather["overall"])
        # -----------------------------------------
    # Farming Advice
    # -----------------------------------------

    st.divider()

    st.subheader("🌱 Farming Advice")

    farming_advice = result["farming_advice"]

    # -----------------------------------------
    # Crop-Specific Advice
    # -----------------------------------------

    st.markdown("### 🌾 Crop-Specific Advice")

    for number, advice_item in enumerate(
        farming_advice["crop_advice"],
        start=1
    ):
        st.write(
            f"**{number}.** {advice_item}"
        )

    # -----------------------------------------
    # Soil & Nutrient Advice
    # -----------------------------------------

    st.markdown("### 🧪 Soil & Nutrient Advice")

    for number, advice_item in enumerate(
        farming_advice["soil_advice"],
        start=1
    ):
        st.write(
            f"**{number}.** {advice_item}"
        )

    # -----------------------------------------
    # Weather Advice
    # -----------------------------------------

    st.markdown("### 🌦️ Weather Advice")

    for number, advice_item in enumerate(
        farming_advice["weather_advice"],
        start=1
    ):
        st.write(
            f"**{number}.** {advice_item}"
        )

    # -----------------------------------------
    # Conditions to Watch
    # -----------------------------------------

    st.markdown("### ⚠️ Conditions to Watch")

    for number, warning in enumerate(
        farming_advice["warnings"],
        start=1
    ):
        st.write(
            f"**{number}.** {warning}"
        )

    # -----------------------------------------
    # Input Summary
    # -----------------------------------------

    st.divider()

    st.subheader("📋 Input Summary")

    input_data = {
        "Parameter": [
            "Nitrogen",
            "Phosphorus",
            "Potassium",
            "Temperature",
            "Humidity",
            "Soil pH",
            "Rainfall"
        ],
        "Value": [
            N,
            P,
            K,
            temperature,
            humidity,
            ph,
            rainfall
        ]
    }

    st.table(input_data)
