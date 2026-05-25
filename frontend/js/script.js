console.log("JS Connected");
const commentTable = document.getElementById("commentTable");
const analyzeBtn = document.getElementById("analyzeBtn");
const videoUrl = document.getElementById("videoUrl");

const totalComments = document.getElementById("totalComments");
const spamComments = document.getElementById("spamComments");
const validComments = document.getElementById("validComments");
const validityRate = document.getElementById("validityRate");
const goodComments = document.getElementById("goodComments");
const neutralComments = document.getElementById("neutralComments");
const badComments = document.getElementById("badComments");

let spamChart;
let sentimentChart;
function createCharts(data) {

    const spamCtx =
        document.getElementById("spamChart");

    const sentimentCtx =
        document.getElementById("sentimentChart");

    // destroy old charts first
    if (spamChart) {
        spamChart.destroy();
    }

    if (sentimentChart) {
        sentimentChart.destroy();
    }
 spamChart = new Chart(spamCtx, {
        type: "doughnut",
        data: {
            labels: [
                "Valid",
                "Spam"
            ],
            datasets: [{
                data: [
                    data.valid_comments,
                    data.spam_comments
                ],
                backgroundColor: [
                    "#00c6ff",
                    "#ff4d4d"
                ]
            }]
        }
     });


     sentimentChart = new Chart(sentimentCtx, {
        type: "pie",
        data: {
            labels: [
                "Positive",
                "Neutral",
                "Negative"
            ],
            datasets: [{
                data: [
                    data.positive_comments,
                    data.neutral_comments,
                    data.negative_comments
                ],
                backgroundColor: [
                    "#00ff99",
                    "#ffcc00",
                    "#ff4444"
                ]
            }]
        }
    });
    // (next step will be chart creation code)
}
function populateTable(comments) {
    commentTable.innerHTML = "";

    comments.forEach(comment => {
        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${comment.comment || "N/A"}</td>
            <td>${comment.spam ? "Yes" : "No"}</td>
            <td>${comment.sentiment || "Not analyzed"}</td>
        `;

        commentTable.appendChild(row);
    });
}

analyzeBtn.addEventListener("click", async (event) => {
    event.preventDefault();

    console.log("Button Clicked");
analyzeBtn.innerText="Analyzing...";
    analyzeBtn.disabled = true; // prevent spam clicks

    try {
        const url = videoUrl.value;
        console.log("URL:", url);

        if (!url) {
            alert("Please enter URL");
            return;
        }

        console.log("Sending Request...");

        const response = await fetch(
            `http://127.0.0.1:8000/fetch-comments?url=${encodeURIComponent(url)}`
        );

        console.log("Response status:", response.status);

        const data = await response.json();
populateTable(data.comments);

        console.log("DATA RECEIVED:", data);

        // ❗ HANDLE ERROR RESPONSE SAFELY
        if (data.error) {
            alert("Backend Error: " + data.error);
            return;
        }

        // ✅ UPDATE DASHBOARD
        totalComments.innerText = data.total_comments || 0;

        spamComments.innerText = data.spam_comments || 0;


createCharts(data);
        validComments.innerText =
            (data.total_comments || 0) - (data.spam_comments || 0);

        const rate =
            data.total_comments > 0
                ? ((data.total_comments - (data.spam_comments || 0)) /
                      data.total_comments) *
                  100
                : 0;

        validityRate.innerText = rate.toFixed(1) + "%";
          goodComments.innerText = data.positive_comments || 0;

        neutralComments.innerText = data.neutral_comments || 0;

        badComments.innerText = data.negative_comments || 0;

    } catch (error) {
        console.error("FETCH ERROR:", error);
        alert("Request failed. Check backend.");
    } finally {
        analyzeBtn.innerText="Analyze";
        analyzeBtn.disabled = false;
    }
});
