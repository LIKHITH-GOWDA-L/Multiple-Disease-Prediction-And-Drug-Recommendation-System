import pickle
import streamlit as st
from streamlit_option_menu import option_menu


# Load Saved Models

diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open('heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open('parkinsons_model.sav', 'rb'))


# Sidebar Navigation

with st.sidebar:
    selected = option_menu(
        '🧠 Multiple Disease Prediction System',
        ['Diabetes Prediction', 'Heart Disease Prediction', "Parkinsons Prediction"],
        icons=['droplet', 'heart', 'activity'],
        menu_icon='stethoscope',
        default_index=0
    )

st.markdown(
    "<h1 style='text-align:center; color:#0078D7;'>💊 Multiple Disease Prediction And Drug Recommendation System</h1>",
    unsafe_allow_html=True
)


# Diabetes Prediction Page

if selected == 'Diabetes Prediction':
    st.markdown("### 🩸 Diabetes Prediction")
    st.write("Enter patient details below to predict diabetes and get recommended medications.")

    col1, col2, col3 = st.columns(3)
    with col1:
        Pregnancies = st.text_input('Number of Pregnancies')
    with col2:
        Glucose = st.text_input('Glucose Level')
    with col3:
        BloodPressure = st.text_input('Blood Pressure')
    with col1:
        SkinThickness = st.text_input('Skin Thickness')
    with col2:
        Insulin = st.text_input('Insulin Level')
    with col3:
        BMI = st.text_input('BMI')
    with col1:
        DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function')
    with col2:
        Age = st.text_input('Age')

    diab_diagnosis = ''

    if st.button('🔍 Diabetes Test Result'):
        if any(x.strip() == '' for x in [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]):
            st.warning("⚠️ Please fill all fields before prediction.")
        else:
            try:
                input_data = [float(Pregnancies), float(Glucose), float(BloodPressure),
                              float(SkinThickness), float(Insulin), float(BMI),
                              float(DiabetesPedigreeFunction), float(Age)]

                diab_prediction = diabetes_model.predict([input_data])

                if diab_prediction[0] == 1:
                    diab_diagnosis = '🩸 The person is likely diabetic.'
                    st.error(diab_diagnosis)
                    st.info("💊 **Recommended Drugs & Lifestyle Tips:**\n"
                            "- Metformin (as prescribed)\n"
                            "- Maintain healthy diet\n"
                            "- Regular exercise\n"
                            "- Monitor sugar levels daily")
                else:
                    diab_diagnosis = '✅ The person is not diabetic.'
                    st.success(diab_diagnosis)
                    st.info("🌿 **Health Tip:** Maintain a balanced diet and regular check-ups.")
            except ValueError:
                st.error("❌ Invalid input! Please enter numeric values only.")


# Heart Disease Prediction Page

if selected == 'Heart Disease Prediction':
    st.markdown("### ❤️ Heart Disease Prediction")

    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.text_input('Age')
    with col2:
        sex = st.text_input('Sex (1 = Male, 0 = Female)')
    with col3:
        cp = st.text_input('Chest Pain Type')
    with col1:
        trestbps = st.text_input('Resting Blood Pressure')
    with col2:
        chol = st.text_input('Serum Cholesterol (mg/dl)')
    with col3:
        fbs = st.text_input('Fasting Blood Sugar > 120 mg/dl')
    with col1:
        restecg = st.text_input('Resting ECG Result')
    with col2:
        thalach = st.text_input('Maximum Heart Rate')
    with col3:
        exang = st.text_input('Exercise Induced Angina')
    with col1:
        oldpeak = st.text_input('ST Depression')
    with col2:
        slope = st.text_input('Slope of Peak Exercise')
    with col3:
        ca = st.text_input('Major Vessels')
    with col1:
        thal = st.text_input('Thal (0=normal,1=fixed,2=reversible)')

    if st.button('🔍 Heart Disease Test Result'):
        if any(x.strip() == '' for x in [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]):
            st.warning("⚠️ Please enter all required fields.")
        else:
            try:
                input_data = [float(age), float(sex), float(cp), float(trestbps), float(chol),
                              float(fbs), float(restecg), float(thalach), float(exang),
                              float(oldpeak), float(slope), float(ca), float(thal)]
                heart_prediction = heart_disease_model.predict([input_data])

                if heart_prediction[0] == 1:
                    st.error("❤️ The person is having heart disease.")
                    st.info("💊 **Recommended Drugs:**\n"
                            "- Aspirin (under medical supervision)\n"
                            "- Statins\n"
                            "- Beta blockers\n"
                            "- Nitroglycerin\n\n"
                            "🏃‍♂️ **Lifestyle Tip:** Avoid smoking, reduce stress, and exercise regularly.")
                else:
                    st.success("✅ The person does not have any heart disease.")
                    st.info("🌿 **Health Tip:** Maintain regular exercise and a low-cholesterol diet.")
            except ValueError:
                st.error("❌ Invalid input! Please enter numeric values only.")

# ================================
# Parkinson's Prediction Page
# ================================
if selected == "Parkinsons Prediction":
    st.markdown("### 🧠 Parkinson's Disease Prediction")

    cols = st.columns(5)
    fields = [
        'MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 'MDVP:Jitter(Abs)',
        'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 'MDVP:Shimmer', 'MDVP:Shimmer(dB)',
        'Shimmer:APQ3', 'Shimmer:APQ5', 'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR',
        'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE'
    ]

    inputs = []
    for i, field in enumerate(fields):
        with cols[i % 5]:
            val = st.text_input(field)
            inputs.append(val)

    if st.button("🔍 Parkinson's Test Result"):
        if any(x.strip() == '' for x in inputs):
            st.warning("⚠️ Please fill all fields before prediction.")
        else:
            try:
                input_data = [float(i) for i in inputs]
                parkinsons_prediction = parkinsons_model.predict([input_data])

                if parkinsons_prediction[0] == 1:
                    st.error("🧠 The person has Parkinson's disease.")
                    st.info("💊 **Recommended Drugs:**\n"
                            "- Levodopa/Carbidopa\n"
                            "- MAO-B inhibitors\n"
                            "- Physical therapy\n"
                            "- Speech therapy")
                else:
                    st.success("✅ The person does not have Parkinson's disease.")
                    st.info("🌿 **Health Tip:** Regular movement exercises and proper diet.")
            except ValueError:
                st.error("❌ Invalid input! Please enter numeric values only.")

# ================================
# Footer with Custom Background
# ================================
def set_bg_from_url(url, opacity=0.9):
    st.markdown(
        f"""
        <style>
            body {{
                background-image: url("{url}");
                background-size: cover;
                background-attachment: fixed;
                background-repeat: no-repeat;
                opacity: {opacity};
            }}
            button:hover {{
                background-color: #0078D7 !important;
                color: white !important;
                transform: scale(1.05);
            }}
        </style>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        """
        <footer style="margin-top:3rem; text-align:center;">
            <p><b>Made by:</b> Likhith Gowda L | Mahammed Taufique | Nanjunda K M</p>
            <p>© 2025 Multiple Disease Prediction System</p>
        </footer>
        """,
        unsafe_allow_html=True
    )

set_bg_from_url("https://images.everydayhealth.com/homepage/health-topics-2.jpg?w=768")
