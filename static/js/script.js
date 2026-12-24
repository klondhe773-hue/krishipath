
console.log("KrishiPath JavaScript Loaded!");

// ==================================
// CROP PROFIT CHART
// ==================================

const profitCanvas = document.getElementById("profitChart");

if (profitCanvas && typeof Chart !== "undefined") {

    const labels = JSON.parse(
        profitCanvas.dataset.labels || "[]"
    );

    const values = JSON.parse(
        profitCanvas.dataset.values || "[]"
    ).map(Number);

    new Chart(profitCanvas, {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: "Profit / Loss (₹)",
                data: values,
                backgroundColor: values.map(value =>
                    value >= 0 ? "#299d66" : "#e05252"
                ),
                borderRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: "Crop Wise Profit Analysis"
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}


// ==================================
// YEARLY PROFIT CHART
// ==================================

const yearCanvas = document.getElementById("yearChart");

if (yearCanvas && typeof Chart !== "undefined") {

    const data = yearCanvas.dataset;

    new Chart(yearCanvas, {
        type: "bar",
        data: {
            labels: [
                data.previousYear,
                data.currentYear
            ],
            datasets: [{
                label: "Yearly Profit (₹)",
                data: [
                    Number(data.previousProfit),
                    Number(data.currentProfit)
                ],
                backgroundColor: [
                    "#9bbfa7",
                    "#176b43"
                ],
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: "Previous Year vs Current Year"
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}


// ==================================
// OPEN CROP POPUP
// ==================================

function openCropPopup() {

    console.log("Add Crop Button Clicked!");

    const popup = document.getElementById("cropPopup");

    if (popup) {
        popup.style.display = "flex";
    } else {
        console.error("Crop Popup Not Found!");
    }
}


// ==================================
// CLOSE CROP POPUP
// ==================================

function closeCropPopup() {

    const popup = document.getElementById("cropPopup");

    if (popup) {
        popup.style.display = "none";
    }
}


// ==================================
// CLOSE POPUP ON OUTSIDE CLICK
// ==================================

document.addEventListener("click", function (event) {

    const popup = document.getElementById("cropPopup");

    if (popup && event.target === popup) {
        closeCropPopup();
    }

});


// CLOSE POPUP USING ESCAPE KEY

document.addEventListener("keydown", function (event) {

    if (event.key === "Escape") {
        closeCropPopup();
    }

});
