
import streamlit as st
import pandas as pd
from datetime import datetime

from semantic_evaluator import SemanticEvaluator
from database import create_database, save_evaluation, get_all_evaluations

st.set_page_config(
    page_title="Semantic Evaluation QA",
    page_icon="🤖",
    layout="centered"
)

create_database()

st.title("🤖 Semantic Evaluation QA")
st.caption("AI-powered hallucination detection using NLI")

st.divider()

st.header("Evaluate a Claim")

evidence = st.text_area("Evidence")
claim = st.text_area("Claim")

if st.button("Evaluate Claim", type="primary"):

    if not evidence.strip() or not claim.strip():
        st.warning("Please enter both Evidence and Claim.")

    else:
        try:
            with st.spinner("Evaluating..."):

                evaluator = SemanticEvaluator()
                result = evaluator.evaluate(evidence, claim)

            verdict = result["verdict"]
            confidence = result["confidence"]
            scores = result["scores"]

            evaluation_date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            save_evaluation(
                evaluation_date,
                evidence,
                claim,
                verdict,
                confidence
            )

            st.success("Evaluation completed!")

            st.subheader("Evaluation Result")
            st.write("Verdict:", verdict)

            st.metric("Confidence", f"{confidence:.2%}")

            st.subheader("Classification Scores")
            st.json(scores)

        except Exception as error:
            st.error(f"Evaluation failed: {error}")


st.divider()

st.header("📋 Permanent Test History")

records = get_all_evaluations()

if records:

    history_df = pd.DataFrame(
        records,
        columns=[
            "ID",
            "Date",
            "Evidence",
            "Claim",
            "Verdict",
            "Confidence"
        ]
    )

    st.dataframe(history_df, use_container_width=True)

    st.metric("Total Evaluations", len(history_df))

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        "📥 Download Test History CSV",
        data=csv_data,
        file_name="semantic_evaluation_history.csv",
        mime="text/csv"
    )

else:
    st.info("No permanent evaluation records found.")
