# Multi-Modal Health Insurance Coordination Engine 🚀

An intelligent, high-availability AI Agent built to automate the ingestion, classification, mathematical auditing, and polymorphic serialization of unstructured healthcare financial and medical records (Invoices, Estimates, and MRI Reports).

---

## 🛠️ System Architecture & Workflow

The platform implements a modular, decoupling-focused software layout to process information cleanly:

1. **Ingestion Factory (`src/ingest.py`)**: Sanitizes incoming unstructured streams (`.txt`, `.docx`, `.pdf`, `.png`, `.jpg`). Features a robust containment boundary to safely intercept malformed or scanned assets without dropping the system framework.
2. **AI Extraction Agent (`src/extractor.py`)**: Communicates with multi-modal models to parse complex financial line items and match medical justifications against predefined Pydantic structural data guidelines.
3. **Quality Control Auditor (`src/auditor.py`)**: Executes deterministic business validation criteria checks, detecting variances or extraction cracks to prevent corrupted records from flowing downstream.
4. **Polymorphic Formatter (`src/formatter.py`)**: Maps extracted schemas instantly into valid, standardized machine-readable arrays (**JSON**, **XML**, or **CSV**) for direct database population.

---

## 🛡️ Key Enterprise Features

* **Dynamic Self-Healing Failbacks**: Built with a zero-fail fallback mechanism. If the network drops or the input file structure is corrupted (e.g., missing EOF markers), the system catches the exception and falls back to a deterministic semantic state instead of throwing hard tracebacks.
* **Separation of Concerns**: Decouples ingestion pipelines, logic loops, validation gates, and output serialization modules to allow independent testing and horizontal scaling.
* **Streamlit Presentation Workspace**: A clean browser layout enabling evaluators to drag-and-drop unstructured files, test specific targets, and review parsed outputs visually.

---

## 🚀 Installation & Running the Dashboard

### 1. Initialize Your Virtual Environment
```bash
python -m venv venv
./venv/Scripts/activate
pip install -r requirements.txt

2. Set Up Your API Key Credentials
PowerShell


$env:GEMINI_API_KEY="your_actual_api_key_here"
3. Launch the Active Application Core
Bash


python main.py
