// function predictLoan() {

//   const loader = document.getElementById("loader");
//   const result = document.getElementById("result");

//   loader.style.display = "block";
//   result.innerHTML = "";

//   const formData = new FormData();
//   formData.append("education", document.getElementById("education").value);
//   formData.append("dependents", document.getElementById("dependents").value);
//   formData.append("employment", document.getElementById("employment").value);
//   formData.append("income", document.getElementById("income").value);
//   formData.append("loan_amount", document.getElementById("loan_amount").value);
//   formData.append("loan_term", document.getElementById("loan_term").value);
//   formData.append("credit_score", document.getElementById("credit_score").value);
//   formData.append("assets", document.getElementById("assets").value);

//   const fileInput = document.getElementById("document");
//   if (fileInput.files.length > 0) {
//     formData.append("document", fileInput.files[0]);
//   }

//   fetch("/predict", {
//     method: "POST",
//     body: formData
//   })
//   .then(res => res.json())
//   .then(data => {
//     loader.style.display = "none";
//     result.innerHTML =
//       data.result === "Approved"
//         ? "✅ <b>Loan Approved</b>"
//         : "❌ <b>Loan Rejected</b>";
//   })
//   .catch(err => {
//     loader.style.display = "none";
//     result.innerHTML = "⚠️ Server Error";
//     console.error(err);
//   });
// }


function predictLoan() {

  // ---- UI ELEMENTS ----
  const loader = document.getElementById("loader");
  const result = document.getElementById("result");

  loader.style.display = "block";
  result.innerHTML = "";

  // ---- FORM DATA ----
  const formData = new FormData();

  // MUST MATCH BACKEND KEYS
  formData.append("education", document.getElementById("education").value);
  formData.append("dependents", document.getElementById("dependents").value);
  formData.append("employment", document.getElementById("employment").value);

  formData.append("income", document.getElementById("income").value);
  formData.append("loan_amount", document.getElementById("loan_amount").value);
  formData.append("loan_term", document.getElementById("loan_term").value);
  formData.append("credit_score", document.getElementById("credit_score").value);
  formData.append("assets", document.getElementById("assets").value);

  // ---- FILE UPLOAD ----
  const fileInput = document.getElementById("document");
  if (fileInput && fileInput.files.length > 0) {
    formData.append("document", fileInput.files[0]);
  }

  // ---- API CALL ----
  fetch("/predict", {
    method: "POST",
    body: formData
  })
  .then(res => res.json())
  .then(data => {
    loader.style.display = "none";

    result.innerHTML =
      data.result === "Approved"
        ? "✅ <b>Loan Approved</b>"
        : "❌ <b>Loan Rejected</b>";
  })
  .catch(err => {
    loader.style.display = "none";
    result.innerHTML = "⚠️ Server Error";
    console.error(err);
  });
}
