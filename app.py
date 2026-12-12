import streamlit as st

from main import get_available_languages, process_transcript


st.set_page_config(
    page_title="YouTube Transcript Extractor",
    page_icon="🎙️",
    layout="centered",
)

st.title("🎙️ YouTube Transcript Extractor")

st.write(
    "Extract, clean and download subtitles from YouTube videos."
)

video_url = st.text_input(
    "YouTube video URL",
    placeholder="Paste your YouTube link here...",
)

# Initialise session state
if "available_languages" not in st.session_state:
    st.session_state.available_languages = []

if "checked_url" not in st.session_state:
    st.session_state.checked_url = ""

if "english_fallback" not in st.session_state:
    st.session_state.english_fallback = False
    
# Find available languages
if st.button("Check available languages", use_container_width=True):

    if not video_url.strip():
        st.warning("Please enter a YouTube URL.")

    else:
        try:
            with st.spinner("Checking available subtitles..."):
                languages = get_available_languages(video_url.strip())

            st.session_state.available_languages = languages
            st.session_state.checked_url = video_url.strip()
            st.session_state.english_fallback = False

            if not languages:
                st.warning("No subtitles are available for this video.")
            else:
                st.success(f"Found {len(languages)} available languages.")

        except Exception as error:
            if "timed out" in str(error).lower():
                st.session_state.available_languages = ["en"]
                st.session_state.checked_url = video_url.strip()
                st.session_state.english_fallback = True

                st.warning(
                    "Language search timed out. English has been selected "
                    "as a fallback. English subtitles may not be available."
                )

            else:
                st.error(f"Could not retrieve languages: {error}")


# Language selection and extraction
if (
    st.session_state.available_languages
    and st.session_state.checked_url == video_url.strip()
):

    selected_language = st.selectbox(
        "Select transcript language",
        options=st.session_state.available_languages,
        key="selected_language"
    )

    if st.button(
        "Extract transcript",
        type="primary",
        use_container_width=True,
    ):

        try:
            with st.spinner("Extracting transcript..."):

                title, raw_text, cleaned_text, output_path = process_transcript(
                    video_url.strip(),
                    selected_language
                )

            if st.session_state.english_fallback:
                st.info("Transcript extracted using the English fallback.")
                
            st.success("Transcript extracted successfully!")

            st.subheader(title)

            st.text_area(
                "Transcript preview",
                value=cleaned_text,
                height=400,
            )

            st.download_button(
                label="Download Cleaned Transcript",
                data=cleaned_text,
                file_name=output_path.name,
                mime="text/plain",
                use_container_width=True,
            )

            st.download_button(
                label="Download Transcript with Timestamp",
                data=raw_text,
                file_name=output_path.name,
                mime="application/x-subrip",
                use_container_width=True,
            )
            
            

        except FileNotFoundError:
            st.error(
                f"No subtitles were found for '{selected_language}'. "
                "This video may not have subtitles in that language."
            )

        except RuntimeError as error:
            error_message = str(error)

            if "429" in error_message or "Too Many Requests" in error_message:
                st.error(
                    "YouTube is temporarily limiting requests from this app. "
                    "Please wait before trying again."
                )
            else:
                st.error(f"Could not extract transcript: {error_message}")

        except Exception as error:
            st.error(f"Something went wrong: {error}")