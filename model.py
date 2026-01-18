import numpy as np
import pickle
import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="ScoreForecast | Predict",
    page_icon="📊",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* Remove default padding */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Background */
body {
    background-color: #f7f9ff;
}

/* Title */
h1 {
    text-align: center;
    color: #0a1f44;
    font-weight: 700;
}

/* Streamlit Button → Magical Button */
div.stButton > button {
    position: relative;
    padding: 14px 40px;
    font-size: 16px;
    font-weight: 600;
    color: white;
    background: linear-gradient(135deg, mediumblue, #6a5acd);
    border: none;
    border-radius: 50px;
    cursor: pointer;
    transition: transform 0.3s ease;
    box-shadow: 0 0 15px rgba(0, 0, 255, 0.4);
}

div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow:
        0 0 15px rgba(0, 0, 255, 0.6),
        0 0 30px rgba(106, 90, 205, 0.6),
        0 0 60px rgba(138, 43, 226, 0.5);
}

/* Result Card */
.result-card {
    background: linear-gradient(135deg, #0a1f44, mediumblue);
    color: white;
    padding: 35px;
    border-radius: 25px;
    text-align: center;
    margin-top: 30px;
    box-shadow: 0 0 30px rgba(0,0,255,0.5);
    animation: fadeIn 0.8s ease-in;
}

.result-score {
    font-size: 64px;
    font-weight: bold;
    margin: 15px 0;
}

.result-status {
    font-size: 22px;
    font-weight: 600;
}

@keyframes fadeIn {
    from {
        transform: translateY(20px);
        opacity: 0;
    }
    to {
        transform: translateY(0);
        opacity: 1;
    }
}

</style>
""", unsafe_allow_html=True)

# ---------------- MODEL FUNCTION ----------------
def student_prediction(input_data):
    input_data = np.array(input_data).reshape(1, -1)

    model = pickle.load(open("Practice.pkl", "rb"))
    predicted_percentage = model.predict(input_data)[0]

    status = "PASS" if predicted_percentage >= 40 else "FAIL"

    return {
        "percentage": round(predicted_percentage, 2),
        "status": status
    }

# ---------------- MAIN APP ----------------
def main():
    st.title("🎓 Student Performance Prediction")

    # Inputs
    study_hours = st.number_input("Study Hours per Day", 0.0, 24.0, 5.0)
    previous_scores = st.number_input("Previous Score (%)", 0, 100, 70)
    attendance = st.number_input("Attendance (%)", 0, 100, 80)

    social_map = {"Low": 0, "Moderate": 1, "High": 2}
    social_media = st.selectbox("Social Media Usage", list(social_map.keys()))
    social_level = social_map[social_media]

    sleep_hours = st.number_input("Sleep Hours", 0.0, 24.0, 7.0)

    stress_map = {"Low": 0, "Medium": 1, "High": 2}
    stress = st.selectbox("Stress Level", list(stress_map.keys()))
    stress_level = stress_map[stress]

    part_time_job = 1 if st.selectbox("Part-Time Job", ["No", "Yes"]) == "Yes" else 0
    internet_access = 1 if st.selectbox("Internet Access", ["No", "Yes"]) == "Yes" else 0
    residence = 1 if st.selectbox("Residence", ["Day Scholar", "Hosteller"]) == "Hosteller" else 0

    arrears = st.number_input("Number of Arrears", 0, 10, 0)

    # Predict Button
    if st.button("Predict"):
        result = student_prediction([
            study_hours,
            previous_scores,
            attendance,
            social_level,
            sleep_hours,
            stress_level,
            part_time_job,
            internet_access,
            residence,
            arrears
        ])

        percentage = result["percentage"]
        status = result["status"]

        if percentage >= 80:
            label = "Excellent 🌟"
            msg = "Outstanding performance! Keep it up!"
        elif percentage >= 60:
            label = "Good 👍"
            msg = "You're doing well. A little more effort will shine!"
        elif percentage >= 40:
            label = "Average 🙂"
            msg = "You passed. Focus on improving further."
        else:
            label = "Needs Improvement 📘"
            msg = "Don't worry. Consistency is the key."

        st.markdown(f"""
        <div class="result-card">
            <h2>🎓 Prediction Result</h2>
            <div class="result-score">{percentage}%</div>
            <div class="result-status">Status: {status}</div>
            <p>{label}<br>{msg}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "<p style='text-align:center; color:gray; margin-top:40px;'>© 2026 ScoreForecast</p>",
        unsafe_allow_html=True
    )

# ---------------- RUN ----------------
if __name__ == "__main__":
    main()
