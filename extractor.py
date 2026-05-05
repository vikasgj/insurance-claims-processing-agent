import pdfplumber
import re
from PyPDF2 import PdfReader


# ---------------- TEXT EXTRACTION ----------------
def extract_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# ---------------- FORM FIELD EXTRACTION ----------------
def extract_form_fields(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        fields = reader.get_fields()

        if not fields:
            return {}

        return {k: v.get('/V') for k, v in fields.items() if v}
    except:
        return {}


# ---------------- CLEANING ----------------
def clean_text(val):
    if not val:
        return None

    val = str(val).strip()

    if len(val) < 2 or len(val) > 100:
        return None

    # Reject obvious label garbage
    bad_words = ["acord", "remarks", "page", "policy number"]
    if any(b in val.lower() for b in bad_words):
        return None

    return val


# ---------------- FIELD EXTRACTORS ----------------
def extract_policy_number(text, form_data):
    # Look through all form field values
    for key, val in form_data.items():
        if val and str(val).isdigit():
            return val  # pick numeric field like 100

    # fallback regex
    match = re.search(r"policy number[:\s]*([0-9]+)", text, re.IGNORECASE)
    return match.group(1) if match else None


def extract_insured_name(text, form_data):
    for key, val in form_data.items():
        if val and isinstance(val, str):
            # pick value that looks like name
            if len(val.split()) >= 2 and val.replace(" ", "").isalpha():
                return val

    # fallback
    match = re.search(r"name contact[:\s]*([A-Za-z ]+)", text, re.IGNORECASE)
    if match:
        return match.group(1).strip()

    return None


def extract_date(text):
    match = re.search(r"\b\d{2}/\d{2}/\d{4}\b", text)
    return match.group(0) if match else None


def extract_estimated_damage(text):
    match = re.search(r"estimate.*?(\d[\d,]*)", text, re.IGNORECASE)
    return match.group(1) if match else None


def extract_description(text):
    lines = text.split("\n")

    for i, line in enumerate(lines):
        if "description of accident" in line.lower():
            desc = []

            for j in range(i + 1, min(i + 6, len(lines))):
                next_line = lines[j].strip()

                # Stop at next section
                if any(x in next_line.lower() for x in [
                    "insured vehicle", "driver", "owner", "plate", "vin"
                ]):
                    break

                if next_line:
                    desc.append(next_line)

            final = " ".join(desc)

            if len(final) < 20 or final.isupper():
                return None

            return final

    return None


# ---------------- SMART FALLBACK (FIXED) ----------------
def smart_fallback(text):
    fallback = {}

    # Only extract policy if clearly labeled
    match = re.search(r"policy number[:\s]*([0-9]+)", text, re.IGNORECASE)
    if match:
        fallback["policy_number"] = match.group(1)

    # Only extract name if clearly labeled
    match = re.search(r"name contact[:\s]*([A-Za-z ]+)", text, re.IGNORECASE)
    if match:
        name = match.group(1).strip()
        if "additional" not in name.lower():
            fallback["insured_name"] = name

    # Date (safe)
    match = re.search(r"\d{2}/\d{2}/\d{4}", text)
    if match:
        fallback["date_of_loss"] = match.group(0)

    return fallback


# ---------------- FINAL CLEANUP ----------------
def final_cleanup(fields):
    for key, val in fields.items():
        if not val:
            continue

        val_lower = val.lower()

        if any(x in val_lower for x in [
            "acord", "additional remarks", "page"
        ]):
            fields[key] = None

    return fields


# ---------------- MAIN EXTRACTION ----------------
def extract_fields(pdf_path):
    text = extract_text(pdf_path)
    form_data = extract_form_fields(pdf_path)

    fields = {
        "policy_number": extract_policy_number(text, form_data),
        "insured_name": extract_insured_name(text, form_data),
        "date_of_loss": extract_date(text),
        "description": extract_description(text),
        "estimated_damage": extract_estimated_damage(text),
    }

    # 🔥 SAFE FALLBACK
    if any(v is None for v in fields.values()):
        fallback = smart_fallback(text)

        for key in fields:
            if not fields[key] and key in fallback:
                fields[key] = fallback[key]

    # 🔥 FINAL CLEAN
    fields = final_cleanup(fields)

    return fields