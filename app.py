import streamlit as st
from rag.preprocess import preprocess_text
from rag.rag_engine import SimpleRAG
from agent.sales_agent import AmazonSalesAgent

# ----------------------------
# Streamlit Page Config (FIRST!)
# ----------------------------
st.set_page_config(
    page_title="Amazon Sales AI Agent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Amazon Sales AI Agent")
st.write("Generate Amazon-aligned sales proposals using RAG + AI")

# ----------------------------
# Load Knowledge Base (Cached)
# ----------------------------
@st.cache_resource
def load_agent():
    with open("data/amazon_corpus.txt", "r", encoding="utf-8") as f:
        corpus = f.read()

    chunks = preprocess_text(corpus)
    rag = SimpleRAG(chunks)
    agent = AmazonSalesAgent(rag)
    return agent

agent = load_agent()

# ----------------------------
# User Input
# ----------------------------
proposal = st.text_area(
    "Enter your proposal",
    height=200,
    placeholder="Example: We propose implementing a scalable AWS-based analytics platform..."
)

# ----------------------------
# Generate Proposal
# ----------------------------
if st.button("Generate Proposal"):
    if proposal.strip() == "":
        st.warning("Please enter a proposal.")
    else:
        with st.spinner("Analyzing proposal and generating document..."):
            ok, context = agent.evaluate_proposal(proposal)

            if not ok:
                st.error("❌ Proposal does not align with Amazon’s business strategy.")
            else:
                proposal_text = agent.generate_proposal(proposal, context)
                agent.save_pdf(proposal_text)

                st.success("✅ Proposal generated successfully!")

                st.subheader("📘 Generated Proposal")
                st.text(proposal_text)

                with open("amazon_proposal.pdf", "rb") as f:
                    st.download_button(
                        label="⬇️ Download Proposal PDF",
                        data=f,
                        file_name="amazon_proposal.pdf",
                        mime="application/pdf"
                    )
