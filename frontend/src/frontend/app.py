import streamlit as st
import requests
import os

API_URL =os.getenv("API_URL","http://127.0.0.1:8000")

st.set_page_config(
    page_title="AI Email Assistant",
    page_icon="📧",
    layout="wide"
)

# Styling
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}
.block-container {
    padding-top: 2rem;
}
.stButton button {
    width: 100%;
    border-radius: 8px;
    height: 42px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

st.title("📧 AI Email Assistant")
st.caption("Your intelligent assistant for writing better emails.")

# Sidebar
st.sidebar.title("Email Assistant")
st.sidebar.write("Choose an operation")

operation = st.sidebar.radio(
    "Select feature",
    ["Generate Email", "Rewrite Email", "Summarize Email"]
)

def call_api(endpoint, payload):
    try:
        with st.spinner("AI is processing your request..."):
            response = requests.post(
                f"{API_URL}/{endpoint}",
                json=payload,
                timeout=60
            )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        st.error(f"Something went wrong: {error}")
        return None


if operation == "Generate Email":

    st.header("Generate a new email")
    st.write("Describe what you want to communicate.")

    instruction = st.text_area(
        "Email instructions",
        placeholder="Example: Request one day of leave from my manager.",
        height=150
    )

    tone = st.selectbox(
        "Choose email tone",
        ["professional", "friendly", "formal", "casual"]
    )

    if st.button("✨ Generate Email"):
        if instruction.strip():
            result = call_api(
                "generate",
                {"instruction": instruction, "tone": tone}
            )

            if result:
                st.success("Email generated successfully!")

                st.subheader(result["subject"])
                st.text_area(
                    "Email body",
                    value=result["body"],
                    height=250
                )
                st.caption(f"Tone: {result['tone']}")
        else:
            st.warning("Please enter your email instructions.")


elif operation == "Rewrite Email":

    st.header("Rewrite an existing email")
    st.write("Improve your email with a different tone.")

    email = st.text_area(
        "Original email",
        placeholder="Paste your email here...",
        height=200
    )

    tone = st.selectbox(
        "Choose new tone",
        ["professional", "friendly", "formal", "casual"]
    )

    if st.button("✨ Rewrite Email"):
        if email.strip():
            result = call_api(
                "rewrite",
                {"email": email, "tone": tone}
            )

            if result:
                st.success("Email rewritten successfully!")
                st.text_area(
                    "Rewritten email",
                    value=result["rewritten_email"],
                    height=250
                )
        else:
            st.warning("Please enter an email.")


elif operation == "Summarize Email":

    st.header("Summarize an email")
    st.write("Understand long emails quickly.")

    email = st.text_area(
        "Email content",
        placeholder="Paste the email you want to summarize...",
        height=250
    )

    if st.button("✨ Summarize Email"):
        if email.strip():
            result = call_api(
                "summarize",
                {"email": email}
            )

            if result:
                st.success("Summary generated successfully!")
                st.text_area(
                    "Email summary",
                    value=result["summary"],
                    height=200
                )
        else:
            st.warning("Please enter an email.")
