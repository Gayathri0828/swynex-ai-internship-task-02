
import streamlit as st

from knowledge_assistant import KnowledgeAssistant


# Page configuration
st.set_page_config(
    page_title="Swynex Support Knowledge Assistant",
    page_icon="💬",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .main-title {
        color: #183b56;
        font-size: 30px;
        font-weight: 700;
        text-align: center;
    }

    .subtitle {
        color: #64748b;
        text-align: center;
        font-size: 15px;
    }

    .answer-box {
        background-color: #eef7f1;
        padding: 18px;
        border-radius: 10px;
        border-left: 5px solid #31845b;
        margin-top: 15px;
    }

    .info-box {
        background-color: #eef3f8;
        padding: 15px;
        border-radius: 10px;
        margin-top: 12px;
    }
</style>
""", unsafe_allow_html=True)


# Load assistant once
@st.cache_resource
def load_assistant():
    return KnowledgeAssistant()


assistant = load_assistant()


# Header
st.markdown(
    '<div class="main-title">Swynex Support Knowledge Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Evidence-based answers from a verified knowledge base</div>',
    unsafe_allow_html=True
)

st.divider()

st.write("### Ask a support question")

st.write(
    "Enter your question below. The assistant retrieves the most "
    "relevant reference answer from its knowledge base."
)


# User input
question = st.text_input(
    "Your question",
    placeholder="Example: How do I reset my password?"
)

if st.button("Get Answer", type="primary", use_container_width=True):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        result = assistant.retrieve(question)

        if result["status"] == "success":

            st.success("Relevant knowledge-base record found.")

            st.markdown(
                f"""
                <div class="answer-box">
                    <h4>Assistant Response</h4>
                    <p>{result["answer"]}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown("### Retrieval Details")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Intent", result["intent"])

            with col2:
                st.metric("Similarity", result["similarity"])

            st.info(f"Expected action: {result['action']}")

            with st.expander("View supporting evidence"):
                st.write(
                    "Reference Case ID:",
                    result["evidence"]["case_id"]
                )
                st.write(
                    "Reference Question:",
                    result["evidence"]["reference_question"]
                )

        elif result["status"] == "abstain":

            st.warning("No sufficiently relevant verified answer was found.")

            st.write(
                "The assistant did not provide an unsupported answer."
            )

            st.write("Similarity:", result["similarity"])

        else:

            st.error(result["message"])


# Footer
st.divider()

st.caption(
    "Swynex Technologies AI Internship | Task 02: "
    "Integrate Model with Knowledge Base"
)

st.caption(
    "Practice application using fictional knowledge-base data."
)
