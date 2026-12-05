def get_recommendation(material, result):

    material = result.get("material", "Unknown").upper()

    valid_materials = [
        "BIODEGRADABLE", "CARDBOARD", "GLASS",
        "METAL", "PAPER", "PLASTIC"
    ]

    if material not in valid_materials:
        material = "Unknown"

    if material == "BIODEGRADABLE":

        return {
            "material": material,
            "status": "Waste",
            "recommendation": "Dispose of it in an organic waste bin for composting where accepted.",
            "reuse_ideas": []
        }

    condition = result.get("condition", "Unknown")
    reuse_ideas = result.get("reuse_ideas", [])

    if material == "Unknown":
        status = "Unknown"

    elif condition == "Clean and Intact" and reuse_ideas:
        status = "Reusable"

    elif condition in [
        "Damaged or Broken",
        "Dirty or Contaminated"
    ]:
        status = "Waste"

    else:
        status = "Unknown"

    return {
        "material": material,
        "status": status,
        "recommendation": result.get(
            "recommendation", "Unable to provide a recommendation."
        ),
        "reuse_ideas": reuse_ideas
        if status == "Reusable" else []
    }