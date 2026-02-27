document.addEventListener('DOMContentLoaded', function () {
  const data = window.DASHBOARD_DATA || { labels: [], nurse_averages: [], physician_averages: [] };
  const ctx = document.getElementById('scoresChart');
  if (!ctx) return;

  // Populate summary metrics
  if (data.labels.length > 0) {
    const nurseAvg = (data.nurse_averages.reduce((a, b) => a + b, 0) / data.nurse_averages.length).toFixed(2);
    const physicianAvg = (data.physician_averages.reduce((a, b) => a + b, 0) / data.physician_averages.length).toFixed(2);
    
    const nurseMetric = document.getElementById('nurse_avg');
    const physicianMetric = document.getElementById('physician_avg');
    const countMetric = document.getElementById('submission_count');
    
    if (nurseMetric) nurseMetric.textContent = nurseAvg;
    if (physicianMetric) physicianMetric.textContent = physicianAvg;
    if (countMetric) countMetric.textContent = data.labels.length;
  }

  // Create professional healthcare chart
  const chart = new Chart(ctx.getContext('2d'), {
    type: 'line',
    data: {
      labels: data.labels,
      datasets: [
        {
          label: 'Nursing Staff Courtesy & Respect',
          data: data.nurse_averages,
          borderColor: '#28A745',
          backgroundColor: 'rgba(40, 167, 69, 0.08)',
          borderWidth: 3,
          fill: true,
          tension: 0.4,
          pointRadius: 6,
          pointHoverRadius: 8,
          pointBackgroundColor: '#28A745',
          pointBorderColor: '#fff',
          pointBorderWidth: 2,
        },
        {
          label: 'Physician Communication & Respect',
          data: data.physician_averages,
          borderColor: '#0047AB',
          backgroundColor: 'rgba(0, 71, 171, 0.08)',
          borderWidth: 3,
          fill: true,
          tension: 0.4,
          pointRadius: 6,
          pointHoverRadius: 8,
          pointBackgroundColor: '#0047AB',
          pointBorderColor: '#fff',
          pointBorderWidth: 2,
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      interaction: {
        mode: 'index',
        intersect: false,
      },
      plugins: {
        legend: {
          display: true,
          position: 'top',
          labels: {
            font: {
              size: 14,
              weight: '600',
            },
            padding: 15,
            usePointStyle: true,
            color: '#212529',
          },
        },
        tooltip: {
          backgroundColor: 'rgba(0, 0, 0, 0.8)',
          titleFont: { size: 14, weight: 'bold' },
          bodyFont: { size: 13 },
          padding: 12,
          displayColors: true,
          borderColor: '#fff',
          borderWidth: 1,
          callbacks: {
            label: function(context) {
              return context.dataset.label + ': ' + context.parsed.y.toFixed(2);
            }
          }
        },
      },
      scales: {
        y: {
          beginAtZero: true,
          min: 0,
          max: 5,
          ticks: {
            stepSize: 1,
            font: { size: 12, weight: '500' },
          },
          title: {
            display: true,
            text: 'Satisfaction Score (1-5)',
            font: { size: 13, weight: '600' },
          },
          grid: {
            color: 'rgba(0, 0, 0, 0.05)',
            drawBorder: true,
          },
        },
        x: {
          ticks: {
            font: { size: 12, weight: '500' },
          },
          title: {
            display: true,
            text: 'Visit Date',
            font: { size: 13, weight: '600' },
          },
          grid: {
            display: false,
            drawBorder: true,
          },
        },
      },
    },
  });
});

