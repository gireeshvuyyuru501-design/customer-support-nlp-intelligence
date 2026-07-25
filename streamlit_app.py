import requests
import streamlit as st

st.set_page_config(
    page_title="Customer Support NLP Intelligence",
    page_icon="🤖",
    layout="centered"
)

st.title("Customer Support NLP Intelligence")
st.write(
    "Analyze customer messages for sentiment, intent, urgency, "
    "keywords, and recommended support routing."
)

default_message = (
    "I've been charged twice for my subscription "
    "and nobody has responded."
)

message = st.text_area(
    "Customer Message",
    value=default_message,
    height=140
)

if st.button("Analyze Message"):
    if not message.strip():
        st.warning("Enter a customer message.")
    else:
        try:
            response = requests.post(
                "http://127.0.0.1:8000/analyze",
                json={"message": message},
                timeout=30
            )

            response.raise_for_status()
            result = response.json()

            st.success("Analysis Complete")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Sentiment", result["sentiment"].title())
                st.metric("Intent", result["intent"].replace("_", " ").title())

            with col2:
                st.metric("Urgency", result["urgency"].title())
                st.metric("Route To", result["recommended_team"])

            st.subheader("Keywords")

            keywords = result.get("keywords", [])

            if keywords:
                for keyword in keywords:
                    st.write(f"• {keyword}")
            else:
                st.write("No keywords detected.")

            with st.expander("JSON Response"):
                st.json(result)

        except requests.exceptions.ConnectionError:
            st.error(
                "FastAPI server is not running. "
                "Start it on port 8000 first."
            )

        except requests.RequestException as exc:
            st.error(f"API request failed: {exc}")