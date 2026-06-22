# import streamlit as st
# import pandas as pd
# import joblib

# model = joblib.load("KNN_Heart.pkl")
# scaler = joblib.load("scalar.pkl")
# expected_columns = joblib.load("columns.pkl")

# st.title("Heart Stroke Prediction By Mahnoor ❤")
# st.markdown("Provide the following details..")

# age = st.slider("Age",18,100,40)
# sex = st.selectbox("Sex", ["Male", "Female"])
# chest_pain = st.selectbox("ChestPainType", ["ATA","NAP","TA","ASY"])
# resting_bp = st.number_input("Resting Blood Pressure(mm Hg)", 80,200,120)
# cholesterol = st.number_input("Cholesterol (mg/dL)",100,600,200)
# fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL",[0,1])
# resting_ecg = st.selectbox("Resting ECG", ["Normal",'ST','LVH'])
# max_hr = st.slider('Max Heart Rate',60,220,150)
# exercise_angina = st.selectbox("Exerice_Induced Angina",["Y","N"])
# oldpeak = st.slider("Oldpeak (ST Depression)",0.0,6.0,1.0)
# st_slope = st.selectbox("ST Slope", ["Up","Flat","Down"])

# if st.button("Predict"):
#     raw_input = {
#         'Age': age,
#         'RestingBP':resting_bp,
#         'Cholesterol': cholesterol,
#         'FastingBS': fasting_bs,
#         'MaxHR': max_hr,
#         'Oldpeak': oldpeak,
#         'Sex_' + sex:1,
#         'ChestPainType_'+ chest_pain:1,
#         "Resting ECG_" + resting_ecg:1,
#         "ExericeAngina_" + exercise_angina:1,
#         "ST Slope_" + st_slope:1
#     }

# # input_df = pd.DataFrame([raw_input])

# # for col in expected_columns:
# #     if col not in input_df.columns:
# #         input_df[col] = 0

# # input_df = input_df[expected_columns]

# # scaled_input = scaler.transform(input_df)
# # prediction = model.predict(scaled_input)[0]



# # 3. DataFrame
# input_df = pd.DataFrame([raw_input])

# # 4. Missing columns
# for col in expected_columns:
#     if col not in input_df.columns:
#         input_df[col] = 0

# # 5. Order columns
# input_df = input_df[expected_columns]

# # 6. Scale
# scaled_input = scaler.transform(input_df)

# # 7. Predict
# prediction = model.predict(scaled_input)
# if prediction ==1:
#     st.error("⚠High Risk of Heart Disease")
# else:
#     st.success("✅Low risk of Heart Disease")

import joblib

model = joblib.load("KNN_Heart.pkl")
scaler = joblib.load("scalar.pkl")

# Check model features
if hasattr(model, 'feature_names_in_'):
    print("Model features:", model.feature_names_in_)
    print("Total:", len(model.feature_names_in_))

# Check scaler features
if hasattr(scaler, 'feature_names_in_'):
    print("Scaler features:", scaler.feature_names_in_)
    print("Total:", len(scaler.feature_names_in_))





