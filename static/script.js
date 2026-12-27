console.log("Dowry or Gifts? Project loaded successfully.");
console.log("Ready to collect and analyse survey responses.");

const totalResponsesElement = document.getElementById("total-responses");

if (totalResponsesElement) {
    fetch("/api/insights")
        .then(response => response.json())
    .then(data => {
        document.getElementById("total-responses").textContent =
            data.total_responses;

        const statusElement = document.getElementById("marital-status");

        statusElement.innerHTML = "";

        data.marital_status.forEach(item => {
            const paragraph = document.createElement("p");
            paragraph.textContent = item[0] + ": " + item[1];
            statusElement.appendChild(paragraph);
        });
        const ctx = document.getElementById("maritalChart").getContext("2d");
new Chart(ctx, {
    type: "pie",
    data: {
        labels: data.marital_status.map(item => item[0]),
        datasets: [{
            label: "Marital Status",
            data: data.marital_status.map(item => item[1])
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                position: "bottom"
            },
            title: {
                display: true,
                text: "Marital Status Distribution"
            }
        }
    }
});
const dowryCtx = document.getElementById("dowryChart").getContext("2d");

new Chart(dowryCtx, {
    type: "bar",
    data: {
        labels: data.dowry_prevalence.map(item => item[0]),
        datasets: [{
            label: "Number of Responses",
            data: data.dowry_prevalence.map(item => item[1])
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false
            },
            title: {
                display: true,
                text: "Perception of Dowry Prevalence"
            }
        }
    }
});
const giftsCtx = document.getElementById("giftsChart").getContext("2d");

new Chart(giftsCtx, {
    type: "bar",
    data: {
        labels: data.expensive_gifts.map(item => item[0]),
        datasets: [{
            label: "Number of Responses",
            data: data.expensive_gifts.map(item => item[1])
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false
            },
            title: {
                display: true,
                text: "Expectations Around Expensive Gifts"
            }
        }
    }
});
const pressureCtx = document.getElementById("pressureChart").getContext("2d");

new Chart(pressureCtx, {
    type: "bar",
    data: {
        labels: data.financial_pressure.map(item => item[0]),
        datasets: [{
            label: "Number of Responses",
            data: data.financial_pressure.map(item => item[1])
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false
            },
            title: {
                display: true,
                text: "Financial Pressure from Gift Expectations"
            }
        }
    }
});
    })
    .catch(error => {
        console.error("Error loading survey responses:", error);
        document.getElementById("total-responses").textContent =
            "Unavailable";
    });
}
    // Handle survey form submission

const surveyForm = document.getElementById("survey-form");

if (surveyForm) {
    surveyForm.addEventListener("submit", function(event) {
        event.preventDefault();

        const formData = new FormData(surveyForm);
        const data = Object.fromEntries(formData.entries());

        fetch("/submit-survey", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        })
        .then(response => response.json())
        .then(result => {
            if (result.error) {
                alert(result.error);
            } else {
                alert("Thank you! Your response has been submitted.");
                surveyForm.reset();
            }
        })
        .catch(error => {
            console.error("Submission error:", error);
            alert("Something went wrong. Please try again.");
        });
    });
}
// Automatically refresh the insights page every 30 seconds
if (document.getElementById("total-responses")) {
    setInterval(() => {
        location.reload();
    }, 30000);
}