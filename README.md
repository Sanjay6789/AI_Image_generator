# 🎨 AI Image Generator using Stable Diffusion

## 📌 Project Overview

AI Image Generator is a Generative AI application that converts natural-language text prompts into AI-generated images.

The application uses a Stable Diffusion text-to-image model through the Hugging Face Inference API and provides a simple Streamlit-based user interface.

Users can enter a positive prompt, provide a negative prompt, configure generation parameters, generate an image, preview it, and download the generated result.

---

## 🎯 Project Objective

The main objective of this project is to build a user-friendly text-to-image generation application using Generative AI.

The project demonstrates:

- Text-to-image generation
- Stable Diffusion
- Hugging Face API integration
- Prompt engineering
- Generation parameter control
- Image processing
- Streamlit UI development
- API security
- Testing and documentation

---

## ✨ Features

- 📝 Positive prompt input
- 🚫 Negative prompt input
- 🎨 AI image generation
- ⚙️ Inference Steps control
- 🎯 Guidance Scale control
- 🌱 Seed control
- 🖼️ Generated image preview
- ⬇️ Image download
- 📊 Generation details
- 🔐 Secure API token management using .env
- ⚠️ Error handling
- 📱 Streamlit-based responsive interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Hugging Face Inference API
- Stable Diffusion
- Hugging Face Diffusers
- Transformers
- Accelerate
- Pillow
- python-dotenv

---

## 🏗️ Project Architecture

```text
User
  │
  ▼
Streamlit UI
  │
  ▼
Positive / Negative Prompt
  │
  ▼
Generation Parameters
(Steps / Guidance Scale / Seed)
  │
  ▼
Hugging Face Inference API
  │
  ▼
Stable Diffusion Model
  │
  ▼
Generated Image
  │
  ├── Preview
  │
  └── Download
📂 Project Structure
AI_Image_Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
└── venv/
Note: .env and venv/ should not be uploaded to GitHub.

⚙️ Installation
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
2. Open the project
cd AI_Image_Generator
3. Create a virtual environment
python -m venv venv
4. Activate the virtual environment
Windows:

venv\Scripts\activate
5. Install dependencies
pip install -r requirements.txt
🔑 Hugging Face API Configuration
Create a .env file in the project root directory.

HF_TOKEN=your_huggingface_token
Do not share or upload the API token publicly.

The .gitignore file is configured to prevent .env from being uploaded to GitHub.

▶️ How to Run
Activate the virtual environment and run:

streamlit run app.py
The application will open in the browser.

🖼️ How to Use
Open the AI Image Generator.

Enter a descriptive positive prompt.

Enter unwanted characteristics in the negative prompt.

Select generation settings.

Click Generate Image.

Wait for the image to be generated.

Preview the generated image.

Download the image using the download button.

⚙️ Generation Parameters
Inference Steps
Controls the number of denoising steps used during image generation.

Higher values can improve image details but may increase generation time.

Guidance Scale
Controls how strongly the generated image follows the text prompt.

Seed
A seed helps control the randomness of generation and can be useful for reproducibility.

🧪 Testing
The application is tested using different categories of prompts.

Test Case 1 — Futuristic City
Positive Prompt:

A futuristic smart city at sunset, modern skyscrapers, green parks, flying cars, cinematic lighting, highly detailed, realistic, 4K
Negative Prompt:

blurry, low quality, distorted, deformed, bad anatomy, extra limbs, extra fingers, watermark, text, duplicate objects
Result:

Image generated successfully and downloaded successfully.

Test Case 2 — Nature
Positive Prompt:

A peaceful mountain landscape with a beautiful lake, snow-covered mountains, sunrise, realistic photography, highly detailed
Negative Prompt:

blurry, low quality, distorted, watermark, text, oversaturated
Expected Result:

A realistic mountain landscape should be generated according to the prompt.

Test Case 3 — Fantasy
Positive Prompt:

A magical fantasy castle floating above the clouds, dramatic sunset, glowing lights, cinematic atmosphere, highly detailed
Negative Prompt:

blurry, low quality, distorted, watermark, text, duplicate objects
Expected Result:

A fantasy castle scene should be generated according to the prompt.

🔐 Security
The Hugging Face API token is stored in the .env file.

The .env file is excluded from Git tracking using .gitignore.

API credentials should never be hard-coded into the application source code or uploaded to a public repository.

🚀 Future Enhancements
Future versions can include:

Image generation history

Multiple image generation

Image-to-image generation

User authentication

Prompt enhancement using an LLM

Cloud deployment

Advanced image editing

Database storage for generation metadata

👨‍💻 Project Type
Generative AI / Text-to-Image Application

📚 Internship Project
This project was developed as part of a Generative AI internship project.

📄 License
This project is created for educational and internship evaluation purposes.