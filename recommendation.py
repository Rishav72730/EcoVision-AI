def get_recommendation(material, result):

    material = material.upper()

    if material == "BIODEGRADABLE":

        return {
            "status": "Waste",
            "recommendation": "Dispose of it in an organic waste bin for composting where accepted.",
            "reuse_ideas": []
        }

    condition = result.get("condition", "Unknown")

    if condition == "Clean and Intact":
        status = "Reusable"

    elif condition in [
        "Damaged or Broken",
        "Dirty or Contaminated"
    ]:
        status = "Waste"

    else:
        status = "Unknown"

    return {
        "status": status,
        "recommendation": result.get(
            "recommendation", "Unable to provide a recommendation."
        ),
        "reuse_ideas": result.get("reuse_ideas", [])
        if status == "Reusable" else []
    }