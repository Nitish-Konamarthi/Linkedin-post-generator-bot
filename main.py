import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post
from urllib.parse import quote

# --- App Configuration ---
LENGTH_OPTIONS = ["Short", "Medium", "Long"]
LANGUAGE_OPTIONS = ["English", "Hinglish"]
TONE_OPTIONS = ["Professional", "Casual", "Inspirational", "Humorous", "Formal"]

# --- Helper Functions ---
@st.cache_resource
def get_few_shot_handler():
    """Loads and caches the FewShotPosts object."""
    try:
        return FewShotPosts()
    except FileNotFoundError:
        st.error("'data/processed_posts.json' not found. Please run the preprocessing script first.")
        return None

# --- Main Application Layout ---
def main():
    """Defines the main layout and functionality of the Streamlit app."""
    st.subheader("LinkedIn Post Generator:")

    fs = get_few_shot_handler()
    if not fs:
        return

    # Initialize session state
    if 'generated_post' not in st.session_state:
        st.session_state.generated_post = ""

    # --- User Input Columns ---
    col1, col2, col3, col4 = st.columns(4)
    tags = fs.get_tags()
    with col1:
        selected_tag = st.selectbox("Topic", options=tags)
    with col2:
        selected_length = st.selectbox("Length", options=LENGTH_OPTIONS)
    with col3:
        selected_language = st.selectbox("Language", options=LANGUAGE_OPTIONS)
    with col4:
        selected_tone = st.selectbox("Tone", options=TONE_OPTIONS)

    # --- Generate Button ---
    if st.button("Generate"):
        with st.spinner("Generating your post..."):
            st.session_state.generated_post = generate_post(
                selected_length, selected_language, selected_tag, selected_tone
            )

    # --- Display Post and Action Buttons ---
    if st.session_state.generated_post:
        st.write("---")
        st.text_area("Generated Post:", value=st.session_state.generated_post, height=250)

        # --- "Share on LinkedIn" button ---
        encoded_post = quote(st.session_state.generated_post)
        linkedin_share_url = f"https://www.linkedin.com/feed/?shareActive=true&text={encoded_post}"
        st.markdown(f'''
        <a href="{linkedin_share_url}" target="_blank" style="text-decoration: none;">
            <button style="background-color: #0077B5; color: white; border: none; padding: 10px 20px; text-align: center; font-size: 16px; margin-top: 10px; cursor: pointer; border-radius: 8px;">
                Share on LinkedIn
            </button>
        </a>
        ''', unsafe_allow_html=True)

# --- Run the App ---
if __name__ == "__main__":
    main()
