/* London Outreach dashboard, completed frontend JavaScript. */

async function renderChart(endpoint, canvasId, type, mapping) {
  try {
    const res = await fetch(endpoint);
    if (!res.ok) throw new Error("API " + res.status);
    const data = await res.json();
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;
    new Chart(canvas, {
      type,
      data: {
        labels: data.map(mapping.label),
        datasets: [{ label: mapping.title, data: data.map(mapping.value) }],
      },
    });
  } catch (e) {
    console.error("chart " + canvasId + " failed:", e);
  }
}

// Data-driven configuration: one entry per chart.
// Adding a fifth chart is a four-line addition to this array.
const charts = [
  {
    endpoint: "/api/temperatures",
    canvasId: "tempChart",
    type: "line",
    mapping: {
      label: r => r.date,
      value: r => r.mean_temp,
      title: "Mean daily °C, last 90 days",
    },
  },
  {
    endpoint: "/api/cold_days_by_month",
    canvasId: "coldChart",
    type: "bar",
    mapping: {
      label: r => r.year + "-" + String(r.month).padStart(2, "0"),
      value: r => r.cold_days,
      title: "Cold days per month",
    },
  },
  {
    endpoint: "/api/temperature_rolling_7d",
    canvasId: "rollingChart",
    type: "line",
    mapping: {
      label: r => r.date,
      value: r => r.rolling_mean,
      title: "7-day rolling mean °C",
    },
  },
  {
    endpoint: "/api/forecast",
    canvasId: "forecastChart",
    type: "line",
    mapping: {
      label: r => r.date,
      value: r => r.max_temp,
      title: "Forecast max °C",
    },
  },
];

charts.forEach(c => renderChart(c.endpoint, c.canvasId, c.type, c.mapping));
