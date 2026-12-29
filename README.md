# AI Image Analyzer

A Python-based image analyzer that uses the Google Gemini API to answer questions about uploaded images.

## Features
- Upload JPG, JPEG, or PNG images.
- Ask questions about an uploaded image.
- Analyze image content using the Gemini API.
- Display the uploaded image and the AI-generated answer.

## Technologies Used
- Python
- Google Gemini API
- Google Generative AI Python SDK
- Streamlit
- Pillow (PIL)
- Prompt Engineering
- Multimodal AI

## Setup
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

   Do not upload `.env` or your real API key to GitHub.

## Run
```bash
streamlit run app.py
```

## How to Use
1. Upload an image.
2. Enter a question, such as `Describe this image`.
3. Click **Analyze**.
4. View the uploaded image and Gemini's answer.

## Main File
`app.py` — provides the Streamlit interface, accepts an image and prompt, sends them to Gemini, and displays the response.
