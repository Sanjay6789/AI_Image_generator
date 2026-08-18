import os
import io
import random
import json
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from huggingface_hub import InferenceClient


# =========================================================
# CONFIGURATION
# =========================================================

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

MODEL_ID = "stabilityai/stable-diffusion-3-medium-diffusers"

OUTPUT_DIR = "generated_images"
METADATA_DIR = "metadata"

# Create folders automatically
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(METADATA_DIR, exist_ok=True)


# =========================================================
# STREAMLIT PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="wide"
)


# =========================================================
# HUGGING FACE CLIENT
# =========================================================

if HF_TOKEN:
    client = InferenceClient(
        provider="hf-inference",
        api_key=HF_TOKEN
    )
else:
    client = None


# =========================================================
# HEADER
# =========================================================

st.title("🎨 AI Image Generator")

st.markdown(
    """
    Generate high-quality AI images from text prompts
    using Stable Diffusion and Hugging Face.
    """
)

st.divider()


# =========================================================
# SIDEBAR SETTINGS
# =========================================================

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


# =========================================================
# PROMPT INPUT
# =========================================================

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


# =========================================================
# GENERATE BUTTON
# =========================================================

generate = st.button(
    "✨ Generate Image",
    type="primary",
    use_container_width=True
)


# =========================================================
# IMAGE GENERATION
# =========================================================

if generate:

    if not HF_TOKEN:

        st.error(
            "Hugging Face token not found. "
            "Please check your .env file."
        )

    elif not prompt.strip():

        st.warning(
            "Please enter a positive prompt."
        )

    else:

        with st.spinner(
            "Generating your image... Please wait ⏳"
        ):

            try:

                # -------------------------------------------------
                # Generate image
                # -------------------------------------------------

                random.seed(seed)

                image = client.text_to_image(
                    prompt=prompt,
                    model=MODEL_ID,
                    negative_prompt=negative_prompt,
                    num_inference_steps=steps,
                    guidance_scale=guidance_scale,
                    seed=seed
                )


                # -------------------------------------------------
                # Create timestamp
                # -------------------------------------------------

                timestamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S"
                )


                # -------------------------------------------------
                # Image filename
                # -------------------------------------------------

                image_filename = (
                    f"generated_{timestamp}seed{seed}.png"
                )

                image_path = os.path.join(
                    OUTPUT_DIR,
                    image_filename
                )


                # -------------------------------------------------
                # Save generated image
                # -------------------------------------------------

                image.save(image_path)


                # -------------------------------------------------
                # Create metadata
                # -------------------------------------------------

                metadata = {
                    "timestamp": timestamp,
                    "prompt": prompt,
                    "negative_prompt": negative_prompt,
                    "model": MODEL_ID,
                    "inference_steps": steps,
                    "guidance_scale": guidance_scale,
                    "seed": seed,
                    "image_file": image_filename
                }


                # -------------------------------------------------
                # Save metadata
                # -------------------------------------------------

                metadata_filename = (
                    f"metadata_{timestamp}seed{seed}.json"
                )

                metadata_path = os.path.join(
                    METADATA_DIR,
                    metadata_filename
                )


                with open(
                    metadata_path,
                    "w",
                    encoding="utf-8"
                ) as file:

                    json.dump(
                        metadata,
                        file,
                        indent=4,
                        ensure_ascii=False
                    )


                # -------------------------------------------------
                # Display generated image
                # -------------------------------------------------

                st.subheader(
                    "🖼️ Generated Image"
                )

                st.image(
                    image,
                    caption="AI Generated Image",
                    use_container_width=True
                )


                # -------------------------------------------------
                # Download image
                # -------------------------------------------------

                image_buffer = io.BytesIO()

                image.save(
                    image_buffer,
                    format="PNG"
                )

                image_bytes = image_buffer.getvalue()


                st.download_button(
                    label="⬇️ Download Image",
                    data=image_bytes,
                    file_name=image_filename,
                    mime="image/png",
                    use_container_width=True
                )


                # -------------------------------------------------
                # Generation details
                # -------------------------------------------------

                st.subheader(
                    "📊 Generation Details"
                )

                col1, col2, col3 = st.columns(3)


                with col1:
                    st.metric(
                        "Inference Steps",
                        steps
                    )


                with col2:
                    st.metric(
                        "Guidance Scale",
                        guidance_scale
                    )


                with col3:
                    st.metric(
                        "Seed",
                        seed
                    )


                # -------------------------------------------------
                # Storage information
                # -------------------------------------------------

                st.info(
                    f"Image saved to: {image_path}"
                )

                st.info(
                    f"Metadata saved to: {metadata_path}"
                )


                st.success(
                    "Image generated and stored successfully! 🎉"
                )


            # -----------------------------------------------------
            # ERROR HANDLING
            # -----------------------------------------------------

            except Exception as e:

                st.error(
                    "Image generation failed. "
                    "Please check your settings and try again."
                )

                st.exception(e)