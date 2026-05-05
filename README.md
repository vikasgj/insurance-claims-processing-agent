# 🚗 Autonomous Insurance Claims Processing Agent

## 📌 Overview

This project implements a lightweight intelligent agent that processes FNOL (First Notice of Loss) insurance documents.

It extracts key information, validates missing data, and routes claims to the appropriate workflow using rule-based logic and smart fallback strategies.

---

## ⚙️ Features

### ✅ 1. Hybrid Data Extraction

* Text extraction using **pdfplumber**
* Form field extraction using **PyPDF2**
* Smart fallback heuristic extraction for unstructured or noisy data

---

### ✅ 2. Field Validation

Identifies missing mandatory fields:

* Policy Number
* Insured Name
* Date of Loss
* Description

---

### ✅ 3. Intelligent Routing

Claims are routed based on business rules:

| Condition                | Route               |
| ------------------------ | ------------------- |
| Missing mandatory fields | Manual Review       |
| Damage < ₹25,000         | Fast Track          |
| Injury detected          | Specialist Queue    |
| Fraud-related keywords   | Investigation       |
| Default                  | Standard Processing |

---

### ✅ 4. Explainable Output

Returns structured JSON output including:

* Extracted fields
* Missing fields
* Recommended route
* Reasoning
* Confidence score

---

## 🧠 Design Approach

The system follows a **multi-layer extraction strategy**:

1. **Structured Extraction**

   * Regex-based and rule-based parsing

2. **Form Field Extraction**

   * Reads embedded PDF form values using PyPDF2  
   * Handles non-semantic field keys (e.g., `Text7`)

3. **Smart Fallback Layer**

   * Uses heuristic pattern matching to simulate AI-like inference

> This approach ensures robustness while avoiding dependency on external APIs.

---

## ⚠️ Important Note

Some FNOL PDFs (such as ACORD templates) may be:

* Blank  
* Partially filled  
* Contain data in non-extractable layers (visual overlays or poorly structured form fields)

In such cases:

* The system avoids extracting incorrect values  
* Fields are marked as missing  
* Claims are routed to **Manual Review**

This ensures **data integrity over false positives**, which is critical in real-world insurance systems.

---

## 📦 Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### 1. Run via CLI

```bash
python main.py sample_inputs/sample.pdf
```

---

### 2. Run via Streamlit UI (Recommended)

```bash
streamlit run app.py
```

Then:

* Upload a PDF file  
* View extracted data  
* See routing decision and reasoning  

---

## 📁 Project Structure

```
insurance-claims-agent/
│
├── app.py              # Streamlit UI
├── main.py             # Entry point
├── extractor.py        # Extraction logic
├── validator.py        # Missing field detection
├── router.py           # Claim routing logic
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── sample_inputs/
│   └── sample.pdf
│
├── outputs/
│   └── result.json
```

---

## 📊 Sample Output

```json
{
  "extractedFields": {
    "policy_number": "100",
    "insured_name": "Vikas G J",
    "date_of_loss": null,
    "description": null,
    "estimated_damage": null
  },
  "missingFields": [
    "date_of_loss",
    "description"
  ],
  "recommendedRoute": "Manual Review",
  "reasoning": "2 mandatory fields missing",
  "confidenceScore": 0.5
}
```

---

## 🚀 Future Improvements

* LLM-based extraction (GPT integration)  
* OCR support for scanned PDFs  
* Field-level confidence scoring  
* API deployment using FastAPI  

---

## 🧑‍💻 Tech Stack

* Python  
* pdfplumber  
* PyPDF2  
* Streamlit  

---

## 💡 Key Insight

The system prioritizes **precision over recall** by avoiding extraction of ambiguous or label-based values, ensuring reliability in downstream decision-making.

---

## 📬 Author

**Vikas G J**