/**
 * SproutSpeech — Lightweight SVG Trend Chart for Progress Dashboard
 */

window.renderClarityTrend = function (svgId, logs) {
  const svg = document.getElementById(svgId);
  if (!svg || !logs || !logs.length) return;

  const width = 640;
  const height = 220;
  const padX = 40;
  const padY = 24;
  const usableW = width - padX * 2;
  const usableH = height - padY * 2;

  const points = logs.map((item, idx) => {
    const x = padX + (logs.length === 1 ? usableW / 2 : (idx / (logs.length - 1)) * usableW);
    const y = padY + usableH - ((item.clarity_score / 100) * usableH);
    return { x, y, label: item.week_label, value: item.clarity_score };
  });

  const polylinePts = points.map((p) => `${p.x},${p.y}`).join(" ");
  const areaPts = `${points[0].x},${height - padY} ${polylinePts} ${points[points.length - 1].x},${height - padY}`;

  const gridLines = [25, 50, 75, 100]
    .map((val) => {
      const y = padY + usableH - ((val / 100) * usableH);
      return `
        <line x1="${padX}" y1="${y}" x2="${width - padX}" y2="${y}" stroke="#e2e8f0" stroke-dasharray="4 4" />
        <text x="6" y="${y + 4}" font-size="11" fill="#64748b">${val}%</text>
      `;
    })
    .join("");

  const dots = points
    .map(
      (p) => `
      <circle cx="${p.x}" cy="${p.y}" r="5" fill="#16a34a" stroke="#ffffff" stroke-width="2" />
      <text x="${p.x}" y="${p.y - 10}" text-anchor="middle" font-size="11" font-weight="700" fill="#166534">${p.value}%</text>
      <text x="${p.x}" y="${height - 4}" text-anchor="middle" font-size="11" fill="#475569">${p.label}</text>
    `
    )
    .join("");

  svg.innerHTML = `
    <defs>
      <linearGradient id="mintArea" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#22c55e" stop-opacity="0.28"/>
        <stop offset="100%" stop-color="#22c55e" stop-opacity="0.02"/>
      </linearGradient>
    </defs>
    ${gridLines}
    <polygon points="${areaPts}" fill="url(#mintArea)" />
    <polyline fill="none" stroke="#16a34a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="${polylinePts}" />
    ${dots}
  `;
};
