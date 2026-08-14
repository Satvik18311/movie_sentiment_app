import streamlit as st
import joblib

model = joblib.load('sentiment_pipeline.pkl')

st.title("🎬 Movie Review Sentiment Analyzer")

user_input = st.text_area("Type review here:", height=100)

if st.button("Analyze"):
    if user_input:
        # Get the probability (e.g., 0.75)
        probabilities = model.predict_proba([user_input])[0]
        confidence = max(probabilities)
        prediction_label = model.predict([user_input])[0]

        # --- DEBUGGING: Show me the score! ---
        # This will show you exactly what number the model is thinking.
        st.write(f"**Debug Score:** {confidence:.2f}")

        # --- STRICTER LOGIC ---
        # Changed from 0.60 to 0.89
        if confidence < 0.89:
            st.warning(f"Sentiment: NEUTRAL 😐")
            st.caption(f"Reason: Score {confidence:.2f} is below 0.89 threshold.")
            
        elif prediction_label == 'positive':
            st.success(f"Sentiment: POSITIVE 😃")
            
        else:
            st.error(f"Sentiment: NEGATIVE 😡")
    else:
        st.warning("Please type something first!")