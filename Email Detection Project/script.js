function checkSpam() {
    let msg = document.getElementById("message").value;

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            "Prediction: " + data.prediction;
    });
}
