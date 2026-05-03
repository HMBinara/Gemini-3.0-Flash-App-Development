🤖 Gemini 2.0 Flash Vision Explorer
An advanced Multimodal AI application powered by Google's latest Gemini 2.0 Flash Preview model. This application enables users to upload images and interact with them using natural language prompts, performing tasks such as image analysis, text extraction (OCR), and complex visual reasoning.

🚀 Overview
This project demonstrates the capabilities of Agentic AI and Multimodal LLMs by integrating Gemini's vision features into a user-friendly web interface. Whether it's reading handwritten prescriptions, counting objects, or explaining complex scenes, this tool provides real-time, high-accuracy insights.

✨ Key Features
Visual Intelligence: Understands and describes complex images in detail.

OCR Capabilities: Efficiently extracts and summarizes text from documents, labels, or handwritten notes.

Multimodal Interaction: Allows users to combine text instructions with visual data for context-aware responses.

Minimalist UI: Built with a clean, glassmorphism-inspired interface using Streamlit.

Fast Execution: Optimized for low-latency performance using the Flash model.

🛠️ Tech Stack
AI Core: Google Gemini 2.0 Flash (Generative AI SDK)

Frontend: Streamlit

Backend: Python

Image Processing: PIL (Pillow)

Environment Management: Python-Dotenv

📂 Project Structure
Plaintext
├── app.py              # Main Streamlit application
├── .env                # API Keys (Excluded from GitHub)
├── .gitignore          # Files/Folders to ignore in Git
├── requirements.txt    # List of required Python libraries
└── README.md           # Project documentation
⚙️ Installation & Setup
Clone the Project:

Bash
git clone https://github.com/YourUsername/Agentic_AI.git
cd Agentic_AI
Setup Virtual Environment:

Bash
   python -m venv .venv
   .\.venv\Scripts\activate
Install Dependencies:

Bash
   pip install -r requirements.txt
Configuration:
Create a .env file in the root directory and add your API key:

Plaintext
GOOGLE_API_KEY=your_gemini_api_key_here
Run the Application:

Bash
streamlit run app.py
📝 Usage
Upload an image (JPG, JPEG, or PNG).

(Optional) Provide a specific question or instruction in the text box.

Click "Generate Response" to receive the AI-generated analysis.

🛡️ Privacy & Security
This project uses Environment Variables to ensure that API keys are never exposed publicly on GitHub. Always ensure your .env file is listed in your .gitignore.

Developed by https://github.com/HMBinara
Computer Science Undergraduate | Data Science & AI Enthusiast
