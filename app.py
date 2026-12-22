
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
# PDF REPORT GENERATION FUNCTION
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
        content.append(
            Paragraph(escape(str(title)), styles["Heading2"])
        )
        content.append(Spacer(1, 8))

    def add_text(value):
        safe_value = escape(str(value))
        content.append(
            Paragraph(safe_value, styles["BodyText"])
        )
        content.append(Spacer(1, 5))

    # Report Title
    content.append(
        Paragraph(
            "AI Crop Recommendation - Farm Analysis Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    # --------------------------------------------------------
    # 1. FARMER INPUT DETAILS
    # --------------------------------------------------------

    add_heading("1. Farmer Input Details")

    input_table = [["Parameter", "Value"]]

    for key, value in input_data.items():
        input_table.append([str(key), str(value)])

    table = Table(
        input_table,
        colWidths=[220, 220]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7),
        ])
    )

    content.append(table)
    content.append(Spacer(1, 15))

    # --------------------------------------------------------
    # 2. CROP RECOMMENDATION
    # --------------------------------------------------------

    add_heading("2. Crop Recommendation")

    crop = result["crop_prediction"]

    add_text(
        "Recommended Crop: " +
        str(crop.get("crop", "N/A"))
    )

    add_text(
        "Model Confidence: " +
        str(crop.get("confidence", "N/A")) + "%"
    )

    add_text("Top 3 Crop Recommendations:")

    for item in crop.get("top_crops", []):

        add_text(
            str(item.get("crop", "N/A")) +
            " - " +
            str(item.get("probability", "N/A")) +
            "%"
        )

    # --------------------------------------------------------
    # 3. SOIL ANALYSIS
    # --------------------------------------------------------

    add_heading("3. Soil and Nutrient Analysis")

    soil = result["soil_analysis"]

    for key, value in soil.items():

        if isinstance(value, dict):

            status = value.get("status", "N/A")

            add_text(
                key.replace("_", " ").title() +
                ": " + str(status)
            )

        else:

            add_text(
                key.replace("_", " ").title() +
                ": " + str(value)
            )

    # --------------------------------------------------------
    # 4. WEATHER ANALYSIS
    # --------------------------------------------------------

    add_heading("4. Weather Analysis")

    weather = result["weather_analysis"]

    for key, value in weather.items():

        if isinstance(value, dict):

            status = value.get("status", "N/A")

            add_text(
                key.replace("_", " ").title() +
                ": " + str(status)
            )

        else:

            add_text(
                key.replace("_", " ").title() +
                ": " + str(value)
            )

    # --------------------------------------------------------
    # 5. FARMING ADVICE
    # --------------------------------------------------------

    add_heading("5. Farming Advice")

    advice = result["farming_advice"]

    sections = [
        "crop_advice",
        "soil_advice",
        "weather_advice",
        "warnings"
    ]

    for section in sections:

        add_heading(
            section.replace("_", " ").title()
        )

        items = advice.get(section, [])

        if isinstance(items, list):

            if items:

                for item in items:
                    add_text("- " + str(item))

            else:
                add_text("No information available.")

        else:
            add_text(items)

    # Build PDF
    pdf.build(content)

    buffer.seek(0)

    return buffer.getvalue()


# ============================================================
# PAGE TITLE
# ============================================================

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

    # --------------------------------------------------------
    # CROP PREDICTION
    # --------------------------------------------------------

    crop_result = result["crop_prediction"]

    st.success(
        f"🌾 Recommended Crop: {crop_result['crop'].upper()}"
    )

    st.metric(
        "Model Confidence",
        f"{crop_result['confidence']:.2f}%"
    )

    # --------------------------------------------------------
    # TOP 3 CROP RECOMMENDATIONS
    # --------------------------------------------------------

    st.subheader("🌾 Top 3 Crop Recommendations")

    top_crops = crop_result["top_crops"]

    col1, col2, col3 = st.columns(3)

    columns = [col1, col2, col3]

    for position, item in enumerate(top_crops):

        if position < 3:

            with columns[position]:

                st.metric(
                    f"#{position + 1}",
                    item["crop"].upper(),
                    f"{item['probability']:.2f}%"
                )

    # --------------------------------------------------------
    # SOIL ANALYSIS
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # WEATHER ANALYSIS
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # FARMING ADVICE
    # --------------------------------------------------------

    st.divider()

    st.subheader("🌱 Farming Advice")

    farming_advice = result["farming_advice"]

    # Crop-Specific Advice

    st.markdown("### 🌾 Crop-Specific Advice")

    for number, advice_item in enumerate(
        farming_advice["crop_advice"],
        start=1
    ):

        st.write(
            f"**{number}.** {advice_item}"
        )

    # Soil and Nutrient Advice

    st.markdown("### 🧪 Soil & Nutrient Advice")

    for number, advice_item in enumerate(
        farming_advice["soil_advice"],
        start=1
    ):

        st.write(
            f"**{number}.** {advice_item}"
        )

    # Weather Advice

    st.markdown("### 🌦️ Weather Advice")

    for number, advice_item in enumerate(
        farming_advice["weather_advice"],
        start=1
    ):

        st.write(
            f"**{number}.** {advice_item}"
        )

    # Conditions to Watch

    st.markdown("### ⚠️ Conditions to Watch")

    for number, warning in enumerate(
        farming_advice["warnings"],
        start=1
    ):

        st.write(
            f"**{number}.** {warning}"
        )

    # --------------------------------------------------------
    # INPUT SUMMARY
    # --------------------------------------------------------

    st.divider()

    st.subheader("📋 Input Summary")

    input_data = {
        "Nitrogen": N,
        "Phosphorus": P,
        "Potassium": K,
        "Temperature": temperature,
        "Humidity": humidity,
        "Soil pH": ph,
        "Rainfall": rainfall
    }

    st.table({
        "Parameter": list(input_data.keys()),
        "Value": list(input_data.values())
    })

    # --------------------------------------------------------
    # PDF REPORT DOWNLOAD
    # --------------------------------------------------------

    st.divider()

    st.subheader("📄 Download Farm Analysis Report")

    pdf_data = create_pdf_report(
        result,
        input_data
    )

    st.download_button(
        label="📥 Download PDF Report",
        data=pdf_data,
        file_name="Farm_Analysis_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )

