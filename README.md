# Contract Analysis & Risk Assessment Bot

A GenAI-powered legal assistant helping SMEs understand contracts, identify risks, and generate legal templates.

## 🚀 Quick Start

1.  **Run the Application**:
    ```bash
    streamlit run app.py
    ```
    The app will open in your browser at `http://localhost:8501`.

2.  **Configuration (Sidebar)**:
    *   **Provider**: Choose "Mock (Free)" to test without costs, or select "OpenAI"/"Anthropic" for real analysis.
    *   **API Key**: Enter your key if using a real provider.

---

## 🛠️ How to Use

### 1. Analyze a Contract
Use this feature to understand an existing legal document.

1.  Go to the **"Analyze Contract"** tab.
2.  **Upload File**: Drag & drop a PDF, DOCX, or TXT file.
    *   *Note: Ensure text in PDFs is selectable (not scanned images).*
3.  **Review Extracted Text**: Expand the "Show extracted text" section to verify the file was read correctly.
4.  Click **"Analyze Contract"**.
5.  **View Results**:
    *   **Summary & Risks**: See the overall risk score (0-100) and high-priority warnings (e.g., "Termination for Convenience").
    *   **Clause Analysis**: Read the contract clause-by-clause.
    *   **Entities**: View extracted parties, dates, and amounts.

### 2. Generate a Template
Use this feature to create a new contract from scratch.

1.  Go to the **"Generate Template"** tab.
2.  **Select Type**: Choose from standard templates (e.g., NDA, Service Agreement).
3.  **Language**: Select English or Hindi.
4.  **Requirements**: (Optional) Add specific details like:
    *   "Payment terms: 50% upfront"
    *   "Notice period: 60 days"
5.  Click **"Generate Template"**.
6.  **Download**: Click the download button to save the generated text file.

## 📁 Project Structure

*   `app.py`: Main application interface.
*   `src/`: Core logic (NLP, LLM integration, File processing).
*   `requirements.txt`: Python dependencies.

## ⚠️ Notes
*   **Mock Mode**: Returns pre-defined dummy data for demonstration.
*   **Real Mode**: Sends data to OpenAI/Anthropic APIs (costs apply).
*   **Privacy**: In local mode, files stay on your machine. In real mode, text is sent to the LLM provider for analysis.
