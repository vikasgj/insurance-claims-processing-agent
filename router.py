def route_claim(fields, missing):
    desc = (fields.get("description") or "").lower()

    try:
        damage = int(''.join(filter(str.isdigit, str(fields.get("estimated_damage") or "0"))))
    except:
        damage = 0

    if missing:
        return "Manual Review", f"{len(missing)} mandatory fields missing: {missing}"

    if any(word in desc for word in ["fraud", "staged", "inconsistent"]):
        return "Investigation", "Suspicious keywords detected in description"

    if "injury" in desc:
        return "Specialist Queue", "Injury-related claim detected"

    if damage and damage < 25000:
        return "Fast Track", f"Estimated damage ₹{damage} is below ₹25,000 threshold"

    return "Standard Processing", "Default routing applied"