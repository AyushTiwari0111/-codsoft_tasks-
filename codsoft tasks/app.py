import streamlit as st
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration


# -----------------------------
# Page Settings
# -----------------------------

st.set_page_config(
    page_title="Image Captioning AI",
    page_icon="🖼️"
)


# -----------------------------
# Title
# -----------------------------

st.title("🖼️ Image Captioning AI")

st.write(
    "Upload an image and AI will generate a caption describing it."
)


# -----------------------------
# Load AI Model
# -----------------------------

@st.cache_resource
def load_model():

    processor = BlipProcessor.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    model = BlipForConditionalGeneration.from_pretrained(
        "Salesforce/blip-image-captioning-base"
    )

    return processor, model


# Load model
with st.spinner("Loading AI model..."):
    processor, model = load_model()


# -----------------------------
# Upload Image
# -----------------------------

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png", "webp"]
)


# -----------------------------
# Generate Caption
# -----------------------------

if uploaded_file is not None:

    # Open uploaded image
    image = Image.open(uploaded_file).convert("RGB")

    # Display image
    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    # Button
    if st.button("✨ Generate Caption"):

        with st.spinner("Analyzing image..."):

            # Process image
            inputs = processor(
                images=image,
                return_tensors="pt"
            )

            # Generate caption
            output = model.generate(
                **inputs,
                max_new_tokens=50
            )

            # Convert output to text
            caption = processor.decode(
                output[0],
                skip_special_tokens=True
            )

        # Display caption
        st.success("Caption Generated!")

        st.subheader("📝 Generated Caption")

        st.write(
            caption.capitalize()
        )


# -----------------------------
# How It Works
# -----------------------------

st.divider()

st.subheader("How does it work?")

st.write("""
1. Upload an image.
2. The AI model analyzes the image.
3. The model identifies objects and actions.
4. The AI generates a description.
5. The caption is displayed below the image.
""")