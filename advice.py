
def generate_advice(
    crop,
    N,
    P,
    K,
    temperature,
    humidity,
    ph,
    rainfall
):
    """
    Generate practical farming recommendations using
    the predicted crop, soil nutrients and weather inputs.
    """

    # Normalize crop name
    crop_name = str(crop).strip().lower()
    crop_name = crop_name.replace(" ", "").replace("_", "").replace("-", "")

    # ==================================================
    # 1. CROP-SPECIFIC RECOMMENDATIONS
    # ==================================================

    crop_advice = {

        "rice": [
            "Check field moisture regularly, particularly during crop establishment and flowering.",
            "Maintain proper field drainage after heavy rainfall to prevent prolonged waterlogging."
        ],

        "maize": [
            "Monitor soil moisture during germination, flowering and grain development.",
            "Avoid prolonged standing water around maize roots."
        ],

        "wheat": [
            "Monitor soil moisture during flowering and grain filling.",
            "Avoid excessive irrigation, especially when rainfall is already sufficient."
        ],

        "cotton": [
            "Monitor soil moisture during flowering and boll development.",
            "Check plants regularly for pest activity and moisture-related stress."
        ],

        "jute": [
            "Maintain suitable soil moisture during crop growth.",
            "Ensure drainage where heavy rainfall causes standing water."
        ],

        "coffee": [
            "Monitor soil moisture and maintain suitable shade and growing conditions.",
            "Check drainage regularly, especially during periods of heavy rainfall."
        ],

        "banana": [
            "Monitor soil moisture regularly because banana requires consistent water availability.",
            "Maintain good drainage to protect roots during heavy rainfall."
        ],

        "coconut": [
            "Monitor soil moisture around the root zone during dry periods.",
            "Maintain good drainage and inspect palms regularly for nutrient or pest problems."
        ],

        "chickpea": [
            "Avoid excessive irrigation because waterlogging can affect chickpea growth.",
            "Monitor soil moisture during flowering and pod development."
        ],

        "kidneybeans": [
            "Maintain suitable soil moisture during flowering and pod formation.",
            "Avoid waterlogging and inspect plants for disease symptoms."
        ],

        "lentil": [
            "Avoid excessive irrigation and maintain well-drained soil.",
            "Monitor crop condition during flowering and pod development."
        ],

        "blackgram": [
            "Maintain suitable soil moisture without allowing prolonged waterlogging.",
            "Monitor the crop for disease symptoms during humid weather."
        ],

        "mungbean": [
            "Monitor soil moisture during flowering and pod development.",
            "Inspect plants regularly during hot weather and avoid unnecessary irrigation."
        ],

        "mothbeans": [
            "Avoid excessive irrigation and monitor soil moisture.",
            "Maintain field drainage and inspect the crop regularly during growth."
        ],

        "pigeonpeas": [
            "Monitor soil moisture during flowering and pod development.",
            "Avoid prolonged waterlogging and maintain good field drainage."
        ],

        "grapes": [
            "Use careful irrigation management and avoid excessive moisture around roots.",
            "Inspect leaves and bunches regularly for disease symptoms, particularly during humid weather."
        ],

        "apple": [
            "Monitor soil moisture and drainage throughout the growing period.",
            "Observe temperature conditions and inspect plants for signs of environmental stress."
        ],

        "mango": [
            "Monitor soil moisture and avoid unnecessary irrigation during wet conditions.",
            "Inspect trees regularly for pest and disease symptoms."
        ],

        "orange": [
            "Maintain suitable soil moisture without excessive irrigation.",
            "Check root-zone drainage and inspect leaves for nutrient deficiency symptoms."
        ],

        "papaya": [
            "Maintain suitable soil moisture and ensure good drainage.",
            "Avoid prolonged waterlogging because papaya roots are sensitive to excess water."
        ],

        "pomegranate": [
            "Use controlled irrigation and monitor soil moisture around the roots.",
            "Inspect fruits and branches regularly for disease symptoms."
        ],

        "watermelon": [
            "Monitor moisture during flowering and fruit development.",
            "Avoid waterlogging and maintain proper field drainage."
        ],

        "muskmelon": [
            "Monitor soil moisture during flowering and fruit development.",
            "Avoid excessive irrigation and maintain well-drained soil."
        ]
    }

    crop_messages = crop_advice.get(
        crop_name,
        [
            f"The model recommends {crop_name}.",
            "Check local agricultural recommendations for this crop's growing requirements."
        ]
    )

    # ==================================================
    # 2. SOIL AND NUTRIENT RECOMMENDATIONS
    # ==================================================

    soil_messages = []

    # Nitrogen
    if N < 40:
        soil_messages.append(
            f"Nitrogen is low (input: {N}). "
            "Have the soil tested and review nitrogen requirements "
            "before deciding on fertilizer application."
        )

    elif N > 100:
        soil_messages.append(
            f"Nitrogen is high (input: {N}). "
            "Avoid unnecessary nitrogen fertilizer and monitor crop growth."
        )

    else:
        soil_messages.append(
            f"Nitrogen is within the project's normal range (input: {N}). "
            "Maintain balanced nutrient management."
        )

    # Phosphorus
    if P < 30:
        soil_messages.append(
            f"Phosphorus is low (input: {P}). "
            "Check soil-test results and consider suitable phosphorus "
            "management before cultivation."
        )

    elif P > 100:
        soil_messages.append(
            f"Phosphorus is high (input: {P}). "
            "Avoid unnecessary phosphorus application and follow soil-test guidance."
        )

    else:
        soil_messages.append(
            f"Phosphorus is within the project's normal range (input: {P}). "
            "Continue balanced nutrient management."
        )

    # Potassium
    if K < 30:
        soil_messages.append(
            f"Potassium is low (input: {K}). "
            "Review soil-test results before selecting a potassium fertilizer."
        )

    elif K > 100:
        soil_messages.append(
            f"Potassium is high (input: {K}). "
            "Avoid unnecessary potassium application and monitor soil nutrient balance."
        )

    else:
        soil_messages.append(
            f"Potassium is within the project's normal range (input: {K}). "
            "Continue monitoring nutrient availability."
        )

    # Soil pH
    if ph < 5.5:
        soil_messages.append(
            f"Soil is strongly acidic (pH: {ph}). "
            "Consider a soil test and consult an agricultural expert "
            "about suitable pH correction."
        )

    elif ph < 6:
        soil_messages.append(
            f"Soil is acidic (pH: {ph}). "
            "Check nutrient availability and obtain soil-test guidance "
            "before making amendments."
        )

    elif ph <= 7.5:
        soil_messages.append(
            f"Soil pH is in the project's suitable range (pH: {ph}). "
            "Continue monitoring soil condition."
        )

    elif ph <= 8.5:
        soil_messages.append(
            f"Soil is alkaline (pH: {ph}). "
            "Check nutrient availability and consult local soil-management guidance."
        )

    else:
        soil_messages.append(
            f"Soil is strongly alkaline (pH: {ph}). "
            "Obtain a soil test and professional advice before applying amendments."
        )

    # ==================================================
    # 3. WEATHER-BASED RECOMMENDATIONS
    # ==================================================

    weather_messages = []

    # Temperature
    if temperature < 15:
        weather_messages.append(
            f"Temperature is low ({temperature}°C). "
            "Monitor the crop for cold stress and check whether "
            "the predicted crop is suitable for the current season."
        )

    elif temperature > 30:
        weather_messages.append(
            f"Temperature is high ({temperature}°C). "
            "Monitor plants for heat stress and check soil moisture regularly."
        )

    else:
        weather_messages.append(
            f"Temperature is moderate ({temperature}°C) "
            "according to the project's threshold. Continue monitoring crop growth."
        )

    # Humidity
    if humidity < 40:
        weather_messages.append(
            f"Humidity is low ({humidity}%). "
            "Monitor leaf condition and soil moisture, especially during hot weather."
        )

    elif humidity > 80:
        weather_messages.append(
            f"Humidity is high ({humidity}%). "
            "Inspect leaves regularly for fungal disease symptoms "
            "and avoid unnecessary overhead irrigation."
        )

    else:
        weather_messages.append(
            f"Humidity is moderate ({humidity}%) according to the project's threshold. "
            "Continue monitoring crop health."
        )

    # Rainfall
    if rainfall < 50:
        weather_messages.append(
            f"Rainfall is low ({rainfall} mm). "
            "Check soil moisture and plan irrigation according to crop requirements."
        )

    elif rainfall > 200:
        weather_messages.append(
            f"Rainfall is high ({rainfall} mm). "
            "Inspect drainage channels and check fields for standing water."
        )

    else:
        weather_messages.append(
            f"Rainfall is moderate ({rainfall} mm) according to the project's threshold. "
            "Continue monitoring field moisture."
        )

    # ==================================================
    # 4. CONDITIONS TO WATCH
    # ==================================================

    warnings = []

    if N < 40:
        warnings.append(
            "Nitrogen deficiency risk: verify soil nutrient levels before cultivation."
        )

    if P < 30:
        warnings.append(
            "Low phosphorus: review soil-test results and nutrient requirements."
        )

    if K < 30:
        warnings.append(
            "Low potassium: check nutrient availability and soil-test recommendations."
        )

    if ph < 5.5:
        warnings.append(
            "Strongly acidic soil: evaluate pH and nutrient availability."
        )

    elif ph > 8.5:
        warnings.append(
            "Strongly alkaline soil: evaluate soil condition and nutrient availability."
        )

    if temperature < 15:
        warnings.append(
            "Low temperature: check crop suitability and monitor cold-related stress."
        )

    elif temperature > 30:
        warnings.append(
            "High temperature: monitor heat stress and crop water requirements."
        )

    if humidity > 80:
        warnings.append(
            "High humidity: inspect crops for fungal diseases."
        )

    if rainfall < 50:
        warnings.append(
            "Low rainfall: check irrigation availability."
        )

    elif rainfall > 200:
        warnings.append(
            "High rainfall: check drainage and possible waterlogging."
        )

    if not warnings:
        warnings.append(
            "No major warning conditions were detected using the project's thresholds. "
            "Continue regular crop and soil monitoring."
        )

    # ==================================================
    # 5. FINAL RESULT
    # ==================================================

    return {
        "crop": crop_name,

        "crop_advice": crop_messages,

        "soil_advice": soil_messages,

        "weather_advice": weather_messages,

        "warnings": warnings,

        "advice": (
            crop_messages
            + soil_messages
            + weather_messages
            + warnings
        )
    }


