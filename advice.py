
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
    Generate farming advice based on predicted crop,
    soil nutrients and environmental conditions.
    """

    # Normalize crop names to handle spaces and spelling formats
    original_crop = str(crop).strip().lower()

    normalized_crop = "".join(
        character for character in original_crop
        if character.isalnum()
    )

    crop_aliases = {
        "kidneybean": "kidneybeans",
        "mungbean": "mungbean",
        "green gram": "mungbean",
        "blackgram": "blackgram",
        "black gram": "blackgram",
        "pigeonpea": "pigeonpeas",
        "pigeon peas": "pigeonpeas",
        "mothbean": "mothbeans",
        "moth beans": "mothbeans"
    }

    crop_name = crop_aliases.get(
        normalized_crop,
        normalized_crop
    )

    # ==========================================
    # CROP-SPECIFIC ADVICE
    # ==========================================

    crop_advice = {
        "rice": [
            "Maintain adequate soil moisture during important growth stages.",
            "Monitor water levels and ensure proper field drainage."
        ],

        "maize": [
            "Maintain sufficient soil moisture during germination and grain development.",
            "Avoid prolonged standing water around the roots."
        ],

        "chickpea": [
            "Avoid excessive irrigation and maintain well-drained soil.",
            "Monitor moisture during flowering and pod development."
        ],

        "kidneybeans": [
            "Maintain moderate soil moisture.",
            "Avoid waterlogging and monitor plant growth regularly."
        ],

        "pigeonpeas": [
            "Maintain suitable soil moisture during establishment.",
            "Ensure good drainage during heavy rainfall."
        ],

        "mothbeans": [
            "Avoid excessive irrigation.",
            "Monitor soil moisture during dry periods."
        ],

        "mungbean": [
            "Maintain moderate soil moisture during flowering.",
            "Monitor the crop for pest and disease symptoms."
        ],

        "blackgram": [
            "Avoid waterlogged soil.",
            "Monitor crop health during humid conditions."
        ],

        "lentil": [
            "Maintain moderate soil moisture.",
            "Avoid excessive irrigation during crop development."
        ],

        "pomegranate": [
            "Use controlled irrigation.",
            "Maintain good drainage around the root zone."
        ],

        "banana": [
            "Maintain regular soil moisture.",
            "Provide adequate nutrients and good drainage."
        ],

        "mango": [
            "Maintain appropriate irrigation.",
            "Avoid excessive moisture around the roots."
        ],

        "grapes": [
            "Manage irrigation carefully during fruit development.",
            "Maintain good drainage and monitor plant health."
        ],

        "apple": [
            "Monitor temperature and moisture conditions.",
            "Maintain suitable soil drainage."
        ],

        "orange": [
            "Maintain consistent soil moisture.",
            "Avoid excessive irrigation."
        ],

        "papaya": [
            "Maintain adequate moisture.",
            "Ensure excellent drainage to protect the root system."
        ],

        "watermelon": [
            "Maintain moisture during fruit development.",
            "Avoid waterlogging."
        ],

        "muskmelon": [
            "Use controlled irrigation.",
            "Avoid excessive moisture during fruit development."
        ],

        "coconut": [
            "Monitor soil moisture during dry periods.",
            "Maintain suitable drainage."
        ],

        "coffee": [
            "Maintain suitable soil moisture.",
            "Ensure good drainage and monitor plant health."
        ],

        "cotton": [
            "Maintain suitable soil moisture.",
            "Monitor the crop regularly for pest and disease symptoms."
        ],

        "jute": [
            "Maintain adequate moisture during crop development.",
            "Ensure proper drainage in waterlogged areas."
        ],

        "wheat": [
            "Use controlled irrigation.",
            "Monitor crop development during high-temperature conditions."
        ]
    }

    crop_messages = crop_advice.get(
        crop_name,
        [
            f"The model recommends {original_crop}.",
            "Follow local agricultural guidance for this crop."
        ]
    )

    # ==========================================
    # SOIL AND NUTRIENT ADVICE
    # ==========================================

    soil_messages = []

    # Nitrogen
    if N < 40:
        soil_messages.append(
            "Nitrogen is low. Consider soil testing and suitable nutrient management."
        )
    elif N > 100:
        soil_messages.append(
            "Nitrogen is high. Avoid unnecessary nitrogen application."
        )
    else:
        soil_messages.append(
            "Nitrogen is within the project's normal range."
        )

    # Phosphorus
    if P < 30:
        soil_messages.append(
            "Phosphorus is low. Consider suitable phosphorus management based on soil testing."
        )
    elif P > 100:
        soil_messages.append(
            "Phosphorus is high. Avoid unnecessary phosphorus application."
        )
    else:
        soil_messages.append(
            "Phosphorus is within the project's normal range."
        )

    # Potassium
    if K < 30:
        soil_messages.append(
            "Potassium is low. Consider suitable potassium management based on soil testing."
        )
    elif K > 100:
        soil_messages.append(
            "Potassium is high. Avoid unnecessary potassium application."
        )
    else:
        soil_messages.append(
            "Potassium is within the project's normal range."
        )

    # Soil pH
    if ph < 5.5:
        soil_messages.append(
            "Soil is strongly acidic. Consider professional soil-management guidance."
        )
    elif ph < 6:
        soil_messages.append(
            "Soil is acidic. Monitor soil pH and consider suitable management."
        )
    elif ph <= 7.5:
        soil_messages.append(
            "Soil pH is within the project's suitable range."
        )
    elif ph <= 8.5:
        soil_messages.append(
            "Soil is alkaline. Monitor nutrient availability."
        )
    else:
        soil_messages.append(
            "Soil is strongly alkaline. Consider professional soil-management guidance."
        )

    # ==========================================
    # WEATHER ADVICE
    # ==========================================

    weather_messages = []

    if temperature < 15:
        weather_messages.append(
            "Temperature is low. Monitor the crop for cold-related stress."
        )
    elif temperature > 30:
        weather_messages.append(
            "Temperature is high. Monitor soil moisture and heat stress."
        )
    else:
        weather_messages.append(
            "Temperature is within the project's moderate range."
        )

    if humidity < 40:
        weather_messages.append(
            "Humidity is low. Monitor crop moisture conditions."
        )
    elif humidity > 80:
        weather_messages.append(
            "Humidity is high. Monitor for moisture-related crop problems."
        )
    else:
        weather_messages.append(
            "Humidity is within the project's moderate range."
        )

    if rainfall < 50:
        weather_messages.append(
            "Rainfall is low. Monitor irrigation requirements."
        )
    elif rainfall > 200:
        weather_messages.append(
            "Rainfall is high. Monitor drainage and excess-water conditions."
        )
    else:
        weather_messages.append(
            "Rainfall is within the project's moderate range."
        )

    # ==========================================
    # CONDITIONS TO WATCH
    # ==========================================

    warnings = []

    if N < 40:
        warnings.append("Low nitrogen needs attention.")

    if P < 30:
        warnings.append("Low phosphorus needs attention.")

    if K < 30:
        warnings.append("Low potassium needs attention.")

    if ph < 5.5 or ph > 8.5:
        warnings.append("Soil pH is outside the project's preferred range.")

    if temperature > 30:
        warnings.append("High temperature may increase crop water requirements.")

    if temperature < 15:
        warnings.append("Low temperature may cause crop stress.")

    if humidity > 80:
        warnings.append("High humidity may increase moisture-related risks.")

    if humidity < 40:
        warnings.append("Low humidity may increase moisture stress.")

    if rainfall > 200:
        warnings.append("High rainfall may increase drainage requirements.")

    if rainfall < 50:
        warnings.append("Low rainfall may increase irrigation requirements.")

    if not warnings:
        warnings.append(
            "No major warning conditions were detected using the project's thresholds."
        )

    # ==========================================
    # FINAL RESULT
    # ==========================================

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

