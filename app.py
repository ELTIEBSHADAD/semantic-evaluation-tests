
import streamlit as st
from semantic_evaluator import SemanticEvaluator

st.set_page_config(
    page_title="Semantic Evaluation QA",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Semantic Evaluation QA")
st.caption("AI-powered hallucination detection using NLI")

st.markdown("### Enter your test data")

evidence = st.text_area(
    "Evidence",
    placeholder="The company was founded in 2020."
)

claim = st.text_area(
    "Claim",
    placeholder="The company was established in 2020."
)

if st.button("Evaluate Claim", type="primary"):

    if not evidence.strip() or not claim.strip():
        st.warning("Please enter both Evidence and Claim.")

    else:
        try:
            with st.spinner("Loading AI model and evaluating..."):

                evaluator = SemanticEvaluator()
                result = evaluator.evaluate(evidence, claim)

            verdict = result["verdict"]

            st.subheader("Evaluation Result")

            if verdict == "supported":
                st.success("SUPPORTED")

            elif verdict == "contradicted":
                st.error("CONTRADICTED")

            else:
                st.warning("NOT VERIFIABLE")

            st.write("**Verdict:**", verdict)

        except Exception as error:
            st.error(f"Evaluation error: {error}")
