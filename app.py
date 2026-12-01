import streamlit as st
import pandas as pd
import joblib
import numpy as np

@st.cache_resource
def load_artifacts():

    model = joblib.load('model_building/best_model.pkl')

    encoder = joblib.load('model_building/label_encoder.pkl')

    return model, encoder


model, encoder = load_artifacts()

symptoms = [
    'fever', 'cough', 'sore_throat', 'runny_nose',
    'sneezing', 'headache', 'body_ache', 'fatigue',
    'chills', 'nausea', 'vomiting', 'diarrhea',
    'abdominal_pain', 'shortness_of_breath', 'chest_pain',
    'loss_of_smell', 'loss_of_taste', 'itchy_eyes',
    'skin_rash', 'joint_pain', 'sensitivity_to_light',
    'dizziness', 'loss_of_appetite', 'frequent_urination',
    'burning_urination', 'excessive_thirst', 'wheezing',
    'stuffy_nose', 'facial_pressure', 'muscle_weakness'
]

st.set_page_config(
    page_title="HealthTrack AI",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 HealthTrack AI")
st.write("Select the symptoms you are currently experiencing.")

st.info(
    "Educational prototype only. This application does not provide "
    "medical diagnoses or replace professional medical advice."
)

symptoms = [
    'fever',
    'cough',
    'sore_throat',
    'runny_nose',
    'sneezing',
    'headache',
    'body_ache',
    'fatigue',
    'chills',
    'nausea',
    'vomiting',
    'diarrhea',
    'abdominal_pain',
    'shortness_of_breath',
    'chest_pain',
    'loss_of_smell',
    'loss_of_taste',
    'itchy_eyes',
    'skin_rash',
    'joint_pain',
    'sensitivity_to_light',
    'dizziness',
    'loss_of_appetite',
    'frequent_urination',
    'burning_urination',
    'excessive_thirst',
    'wheezing',
    'stuffy_nose',
    'facial_pressure',
    'muscle_weakness'
]

selected_symptoms = []

st.subheader("Select Your Symptoms")

for symptom in symptoms:

    if st.checkbox(symptom.replace('_', ' ').title()):
        selected_symptoms.append(symptom)

if st.button("Predict Conditions"):

    if len(selected_symptoms) == 0:

        st.error("Please enter at least one symptom")

    else:

        # Convert selected symptoms into binary features
        input_data = {}

        for symptom in symptoms:
            input_data[symptom] = (
                1 if symptom in selected_symptoms else 0
            )

        input_df = pd.DataFrame([input_data])

        # Generate predictions
        try:
            predictions = model.predict_proba(input_df)[0]

            top_3_indices = np.argsort(predictions)[::-1][:3]

            results = []

            for index in top_3_indices:
                condition_encoded = model.classes_[index]

                condition_name = encoder.inverse_transform(
                    [condition_encoded]
                )[0]

                confidence = predictions[index] * 100

                results.append({
                    'condition': condition_name,
                    'confidence': confidence
                })

            st.session_state['selected_symptoms'] = selected_symptoms
            st.session_state['prediction_results'] = results

            st.switch_page("pages/2_Results.py")

        except Exception:
            st.error("Unable to predict conditions at this time")