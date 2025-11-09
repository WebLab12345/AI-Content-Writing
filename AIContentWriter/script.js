// script.js
async function generateJobDescription() {
    const jobTitle = document.getElementById("jobTitle").value;
    const responsibilities = document.getElementById("responsibilities").value;
    const keywords = document.getElementById("keywords").value;

    const response = await fetch("http://127.0.0.1:5000/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            job_title: jobTitle,
            responsibilities: responsibilities,
            keywords: keywords,
        }),
    });

    const data = await response.json();
    if (data.job_description) {
        document.getElementById("output").textContent = data.job_description;
    } else {
        document.getElementById("output").textContent = "Error: " + data.error;
    }
}
