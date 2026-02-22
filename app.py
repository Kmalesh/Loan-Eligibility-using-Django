


# from flask import Flask, request, jsonify, render_template
# import numpy as np
# import pickle
# import pyodbc

# app = Flask(__name__)

# # ================= DATABASE CONNECTION =================
# def get_connection():
#     return pyodbc.connect(
#         "DRIVER={ODBC Driver 17 for SQL Server};"
#         "SERVER=localhost;"
#         "DATABASE=LoanApprovalDB;"
#         "Trusted_Connection=yes;"
#     )

# # ================= LOAD MODEL =================
# model = pickle.load(open("model.pkl", "rb"))
# scaler = pickle.load(open("scaler.pkl", "rb"))

# # ================= HOME PAGE =================
# @app.route("/")
# def index():
#     return render_template("index.html")

# # ================= PREDICT API =================
# @app.route("/predict", methods=["POST"])
# def predict():

#     # -------- FORM DATA --------
#     education = request.form.get("education")
#     dependents = int(request.form.get("dependents"))
#     employment = request.form.get("employment")
#     income = float(request.form.get("income"))
#     loan_amount = float(request.form.get("loan_amount"))
#     loan_term = int(request.form.get("loan_term"))
#     credit_score = int(request.form.get("credit_score"))
#     assets = float(request.form.get("assets"))

#     # -------- FILE --------
#     file = request.files.get("document")

#     # -------- ENCODING --------
#     education_val = 0 if education.lower() == "graduate" else 1
#     self_emp_val = 1 if employment.lower() == "yes" else 0

#     # -------- INPUT ARRAY --------
#     input_data = np.array([[
#         dependents,
#         education_val,
#         self_emp_val,
#         income,
#         loan_amount,
#         loan_term,
#         credit_score,
#         assets
#     ]])

#     scaled_data = scaler.transform(input_data)
#     prediction = model.predict(scaled_data)[0]

#     loan_status = "Approved" if prediction == 1 else "Rejected"

#     # -------- SAVE TO DATABASE --------
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#         INSERT INTO LoanApplications
#         (applicant_name, income, assets, loan_amount,
#          loan_status, document_name, document_data)
#         VALUES (?, ?, ?, ?, ?, ?, ?)
#     """, (
#         education,              # using education as name (can change later)
#         income,
#         assets,
#         loan_amount,
#         loan_status,
#         file.filename if file else None,
#         file.read() if file else None
#     ))

#     conn.commit()
#     cursor.close()
#     conn.close()

#     return jsonify({"result": loan_status})

# # ================= RUN APP =================
# if __name__ == "__main__":
#     app.run(debug=True)
    
    
    
    
    
from flask import Flask, request, jsonify, render_template
import numpy as np
import pickle
import pyodbc

app = Flask(__name__)

# ================= DATABASE CONNECTION =================
def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=LoanApprovalDB;"
        "Trusted_Connection=yes;"
    )

# ================= LOAD MODEL =================
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# ================= HOME PAGE =================
@app.route("/")
def index():
    return render_template("index.html")

# ================= PREDICT API =================
@app.route("/predict", methods=["POST"])
def predict():

    # -------- FORM DATA --------
    education = request.form.get("education")          # graduate / not graduate
    dependents = int(request.form.get("dependents"))  # 0,1,2,3
    employment = request.form.get("employment")        # yes / no

    income = float(request.form.get("income"))
    loan_amount = float(request.form.get("loan_amount"))
    loan_term = int(request.form.get("loan_term"))
    credit_score = int(request.form.get("credit_score"))
    assets = float(request.form.get("assets"))

    # -------- FILE --------
    file = request.files.get("document")

    # -------- ENCODING (SAME AS TRAINING) --------
    education_val = 0 if education.lower() == "graduate" else 1
    self_emp_val = 1 if employment.lower() == "yes" else 0

    # -------- INPUT ARRAY --------
    input_data = np.array([[
        dependents,
        education_val,
        self_emp_val,
        income,
        loan_amount,
        loan_term,
        credit_score,
        assets
    ]])

    scaled_data = scaler.transform(input_data)
    prediction = model.predict(scaled_data)[0]

    loan_status = "Approved" if prediction == 1 else "Rejected"

    # -------- SAVE TO DATABASE --------
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO LoanApplications
        (applicant_name, income, assets, loan_amount,
         loan_status, document_name, document_data)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        education,  # (same as your old code)
        income,
        assets,
        loan_amount,
        loan_status,
        file.filename if file else None,
        file.read() if file else None
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"result": loan_status})

# ================= RUN APP =================
if __name__ == "__main__":
    app.run(debug=True)
