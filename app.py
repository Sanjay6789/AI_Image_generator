import os
import io
import random

import streamlit as st
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
from PIL import Image


# -----------------------------
# Configuration
# -----------------------------
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL_ID = "stabilityai/stable-diffusion-3-medium-diffusers"

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="wide"
)


# -----------------------------
# Hugging Face Client
# -----------------------------
if HF_TOKEN:
    client = InferenceClient(
        provider="hf-inference",
        api_key=HF_TOKEN
    )
else:
    client = None


# -----------------------------
# Header
# -----------------------------
st.title("🎨 AI Image Generator")
st.markdown(
    "Generate high-quality AI images from text prompts using "
    "Stable Diffusion."
)

st.divider()


# -----------------------------
# Sidebar Settings
# -----------------------------
with st.sidebar:
    st.header("⚙️ Generation Settings")

    steps = st.slider(
        "Inference Steps",
        min_value=10,
        max_value=50,
        value=28,
        step=1
    )

    guidance_scale = st.slider(
        "Guidance Scale",
        min_value=1.0,
        max_value=15.0,
        value=7.5,
        step=0.5
    )

    seed = st.number_input(
        "Seed",
        min_value=0,
        max_value=999999999,
        value=42,
        step=1
    )

    st.caption(
        "Higher steps can improve detail but may increase generation time."
    )


# -----------------------------
# Prompt Section
# -----------------------------
st.subheader("📝 Enter Your Prompt")

prompt = st.text_area(
    "Positive Prompt",
    placeholder=(
        "Example: A futuristic city at sunset, "
        "cinematic lighting, ultra detailed, realistic"
    ),
    height=120
)

negative_prompt = st.text_area(
    "Negative Prompt",
    placeholder=(
        "Example: blurry, low quality, distorted, "
        "extra fingers, watermark"
    ),
    height=100
)


# -----------------------------
# Generate Image
# -----------------------------
generate = st.button(
    "✨ Generate Image",
    type="primary",
    use_container_width=True
)


if generate:

    if not HF_TOKEN:
        st.error(
            "Hugging Face token not found. "
            "Please check your .env file."
        )

    elif not prompt.strip():
        st.warning("Please enter a positive prompt.")

    else:

        with st.spinner("Generating your image... ⏳"):

            try:
                # Use seed for reproducible generation
                random.seed(seed)

                image = client.text_to_image(
                    prompt=prompt,
                    model=MODEL_ID,
                    negative_prompt=negative_prompt,
                    num_inference_steps=steps,
                    guidance_scale=guidance_scale,
                    seed=seed
                )

                # Display generated image
                st.subheader("🖼️ Generated Image")

                st.image(
                    image,
                    caption="AI Generated Image",
                    use_container_width=True
                )

                # Convert image to PNG bytes
                image_buffer = io.BytesIO()
                image.save(image_buffer, format="PNG")

                image_bytes = image_buffer.getvalue()

                # Download button
                st.download_button(
                    label="⬇️ Download Image",
                    data=image_bytes,
                    file_name="ai_generated_image.png",
                    mime="image/png",
                    use_container_width=True
                )

                # Metadata
                st.subheader("📊 Generation Details")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Steps", steps)

                with col2:
                    st.metric("Guidance Scale", guidance_scale)

                with col3:
                    st.metric("Seed", seed)

                st.success(
                    "Image generated successfully! 🎉"
                )

            except Exception as e:
                st.error(
                    "Image generation failed. "
                    "Please check your settings and try again."
                )

                st.exception(e)