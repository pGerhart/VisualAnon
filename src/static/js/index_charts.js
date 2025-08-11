function LoadChart(url, canvas, chart, card_id) {
    if (canvas) {
        $.ajax({
            url: url,
            type: 'post',
            contentType: 'application/json',
            dataType: 'json',
            data: JSON.stringify(EvaluateForm()),
            success: function (data) {
                $(card_id).attr("hidden", false);
                chart.data = data.data;
                chart.update();
            },
            error: function () {
                $(card_id).attr("hidden", true);
            }
        });
    }
}
function numberWithSpaces(x) {
    return x.toString().replace(/\B(?=(\d{3})+(?!\d))/g, " ");
}

var fullDistributionCard = $("#fullDistributionCard")
var fullDistributionCanvas = $("#fullDistributionCS");
var fullDistributionChart = new Chart(fullDistributionCanvas, {
    type: 'doughnut',
    data: {},
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false,
            },
            title: {
                display: true,
                text: 'Distribution of all variables',
                font: {
                    size: 15
                }
            },
            tooltip: {
                callbacks: {
                    title: function (tooltipItem) {
                        return tooltipItem[0].dataset.label
                    },
                    label: function (tooltipItem) {
                        return `${tooltipItem.label}: ${numberWithSpaces(tooltipItem.raw)}`
                    }
                },
            },
        },
    },
});


var districtDistributionCard = $("#districtDistributionCard")
var districtDistributionCanvas = $("#districtDistributionCS");
var districtDistributionChart = new Chart(districtDistributionCanvas, {
    type: 'bar',
    data: {},
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false,
            },
            title: {
                display: true,
                text: 'Distribution of the district population by age',
                font: {
                    size: 15
                }
            },
            tooltip: {
                callbacks: {
                    title: function (tooltipItem) {
                        return `age: ${tooltipItem[0].label}`
                    },
                    label: function (tooltipItem) {
                        return numberWithSpaces(tooltipItem.raw)
                    }
                },
            },
        },
        scales: {
            yAxis: {
                ticks: {
                    callback: function (value) {
                        return numberWithSpaces(value);
                    },
                },
            },
        },
    },
});


var heightDistributionCard = $("#heightDistributionCard")
var heightDistributionCanvas = $("#heightDistributionCS");
var heightDistributionChart = new Chart(heightDistributionCanvas, {
    type: 'bar',
    data: {},
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false,
            },
            title: {
                display: true,
                text: 'Distribution of the heights in this sex and age bucket',
                font: {
                    size: 15
                }
            },
            tooltip: {
                callbacks: {
                    title: function (tooltipItem) {
                        return `height: ${tooltipItem[0].label}`
                    },
                    label: function (tooltipItem) {
                        fraction = tooltipItem.raw
                        return fraction.toLocaleString("en", { style: "percent" })
                    }
                },
            },
        },
        scales: {
            yAxis: {
                ticks: {
                    callback: function (value) {
                        return value.toLocaleString('en', { style: 'percent' });
                    },
                },
            },
        },
    },
});


var weightDistributionCard = $("#weightDistributionCard")
var weightDistributionCanvas = $("#weightDistributionCS");
var weightDistributionChart = new Chart(weightDistributionCanvas, {
    type: 'bar',
    data: {},
    options: {
        responsive: true,
        plugins: {
            legend: {
                display: false,
            },
            title: {
                display: true,
                text: 'Distribution of the weights in this sex and age bucket',
                font: {
                    size: 15
                }
            },
            tooltip: {
                callbacks: {
                    title: function (tooltipItem) {
                        return `weight: ${tooltipItem[0].label}`
                    },
                    label: function (tooltipItem) {
                        fraction = tooltipItem.raw
                        return fraction.toLocaleString("en", { style: "percent" })
                    }
                },
            },
        },
        scales: {
            yAxis: {
                ticks: {
                    callback: function (value) {
                        return value.toLocaleString('en', { style: 'percent' });
                    },
                },
            },
        },
    },
});

