from pathlib import Path
import pypandoc

source_path = Path("/mnt/data/Pasted text(3).txt")
source = source_path.read_text(encoding="utf-8")

# Preserve the supplied app.py code exactly as provided, while moving it into
# a clearly labeled, collapsible GitHub README section.
code_start = source.index("import json")
code_end = source.index(" USE THIS CODE", code_start)
app_code = source[code_start:code_end].rstrip()

readme = f"""# Drone Security Analyst

<p align="center">
  <strong>An AI-assisted drone security monitoring and analysis system</strong><br>
  Built with Python, Streamlit, Gemini AI, and SQLite.
</p>

<p align="center">
  <em>AI observes, code decides, memory adds context, and the camera feed is never trusted.</em>
</p>

---

## Overview

Drone Security Analyst analyses security-camera frame descriptions, identifies objects, detects suspicious activity, and generates alerts using deterministic security rules.

The application combines:

| Component | Role |
|---|---|
| **Gemini AI** | Interprets frame descriptions and answers questions about security events. |
| **Python rule engine** | Makes security decisions and generates alerts. |
| **SQLite** | Stores and indexes analysed frame events during the application session. |
| **Streamlit** | Provides an interactive security monitoring dashboard. |

You can run the application without a Gemini API key using keyword-based analysis. Gemini features are optional.

## Features

- AI-powered frame interpretation using Gemini.
- Standalone keyword-based analysis without an API key.
- Runtime Gemini API key entry through the dashboard.
- Security alerts for suspicious activity.
- Night-time person and vehicle detection.
- Person loitering detection.
- Repeated vehicle visit detection.
- Low battery alerts.
- Missing telemetry/location alerts.
- Prompt-injection and manipulation text detection.
- Manual security frame descriptions.
- Optional image upload and AI-based image description.
- Event logs and searchable records.
- AI-powered security log Q&A.
- Deterministic rule-based alert generation.

## Architecture

```text
Camera Frame / Manual Description
              |
              v
       Frame Interpretation
              |
       +------+------+
       |             |
       v             v
    Gemini AI    Keyword Parser
       |             |
       +------+------+
              |
              v
       Safety Merge Layer
              |
              v
       Python Rule Engine
              |
       +------+------+
       |             |
       v             v
     Alerts       Event Logs
                     |
                     v
                  SQLite
                     |
                     v
             Streamlit Dashboard
                     |
                     v
              AI Security Q&A
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Dashboard | Streamlit |
| AI model | Google Gemini |
| Data processing | Pandas |
| Database | SQLite |
| Testing | Pytest |
| AI integration | Google Gen AI SDK |

## Project Structure

```text
drone-agent/
│
├── app.py
├── agent.py
├── data.py
├── test_agent.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .streamlit/
    └── secrets.toml  # Optional local configuration
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/abhishekverma181/drone-agent.git
cd drone-agent
```

### 2. Add the Gemini API-key interface to `app.py`

If your checkout does not already contain the runtime Gemini API-key interface, open `app.py`:

```bash
cd ~/drone-agent
nano app.py
```

Delete the existing contents of `app.py` and paste the complete code below. Save with `Ctrl + O`, press `Enter`, then exit with `Ctrl + X`.

<details>
<summary><strong>Show complete app.py code (click to expand)</strong></summary>

```python
{app_code}
```

</details>

The application will then allow users to enter their own Gemini API key in the sidebar. The key is held in Streamlit session state for that session.

### 3. Create a virtual environment

**Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\\\\Scripts\\\\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

Start the dashboard:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open that URL in your browser.

---

## Using the Application

### Option 1: Standalone Mode (No API Key)

You can explore the dashboard without configuring any API key.

Standalone mode supports:

- Keyword-based object identification.
- Rule-based security alerts.
- Event logs.
- Search functionality.
- Battery and telemetry alerts.
- Suspicious activity detection.

### Option 2: Enable Gemini AI

To enable Gemini-powered features:

1. Obtain your own API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Open the Drone Security Analyst dashboard.
3. Find **Gemini API Setup** in the sidebar.
4. Paste your API key into the password field.
5. Click **Save API Key**.
6. The application will enable Gemini AI features for your session.

Gemini enables:

- AI-based frame interpretation.
- Image description.
- Natural-language security log questions.

**API key information:**

- Each user should provide their own API key.
- The key is kept in the user's Streamlit session state.
- It is not saved to the project files by this interface.
- The key must be entered again in a new session unless configured separately.
- Google API usage may be subject to the user's own account limits and billing terms.

> **Security note:** Never publish your API key in GitHub, source code, screenshots, or public documentation.

## Adding Security Frames

The sidebar provides an **Add a frame** section.

You can:

1. Select a date and time.
2. Choose a security zone.
3. Set the drone battery percentage.
4. Upload a photo (requires Gemini).
5. Or enter a manual frame description.

Click **Add frame** to analyse and add the event.

## Dashboard Sections

| Section | Purpose |
|---|---|
| Alerts | Displays generated security alerts |
| Log | Displays analysed security events |
| Search | Searches events by object or description |
| Ask | Answers questions about the security log using Gemini |

---

## Security Design Principles

### 1. AI Does Not Control Security Decisions

Gemini helps interpret frame descriptions. Python rules independently determine whether an event triggers an alert.

### 2. Untrusted Camera Input

Camera descriptions are treated as untrusted data. Instructions embedded in descriptions must not override the system's analysis rules.

### 3. Safety Merge Layer

The merge layer prevents the AI interpretation from making a keyword-detected person disappear from the results.

### 4. Deterministic Alert Generation

Security alerts are generated using predefined Python rules rather than relying exclusively on AI-generated decisions.

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

Check Python syntax:

```bash
python -m py_compile app.py agent.py data.py
```

The tests cover scenarios such as:

- Vehicle detection.
- Night-time activity.
- Person loitering.
- Repeated vehicle visits.
- Prompt manipulation attempts.
- Safety checks against AI misclassification.

---

## Current Limitations

This project is an experimental security-analysis prototype.

- It does not currently perform real-time video object detection.
- Sample frame descriptions are provided as simulated input.
- Users can manually add descriptions or upload images for AI interpretation.
- It does not autonomously control drones.
- SQLite currently uses an in-memory database.
- Event data and manually added frames are not persistent across application restarts.
- Keyword analysis is a basic fallback and may miss objects or misclassify descriptions.
- AI interpretation can make mistakes and should not replace human verification.

## Future Improvements

- Real-time camera stream integration.
- Video-based object detection.
- Drone telemetry integration.
- Persistent event storage.
- Advanced anomaly detection.
- Multi-camera monitoring.
- Improved security analytics.

---

## Author

**Soyam Arya**

GitHub: [@honestcorrupt](https://github.com/honestcorrupt)

Project: Drone Security Analyst

## Disclaimer

This project is intended for educational, experimental, and authorized security-monitoring purposes. AI-generated interpretations and automated alerts should be verified by a human operator.
"""

output_path = Path("/mnt/data/README.md")
pypandoc.convert_text(
    readme,
    "md",
    format="md",
    outputfile=str(output_path),
    extra_args=["--standalone"],
)
print(f"Created: {output_path}")
print(f"README size: {output_path.stat().st_size:,} bytes")
