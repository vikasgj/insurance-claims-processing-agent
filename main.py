import json
import os
import sys
from extractor import extract_text, extract_fields
from validator import find_missing
from router import route_claim


def process_file(pdf_path):
    fields = extract_fields(pdf_path)
    missing = find_missing(fields)
    route, reason = route_claim(fields, missing)

    confidence = 1 - (len(missing) / 4)

    return {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason,
        "confidenceScore": round(confidence, 2)
    }


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)

    pdf_path = sys.argv[1] if len(sys.argv) > 1 else "sample_inputs/sample.pdf"

    result = process_file(pdf_path)

    print(json.dumps(result, indent=4))

    with open("outputs/result.json", "w") as f:
        json.dump(result, f, indent=4)