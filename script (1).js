async function analyze() {
    const data = {
        dish: document.getElementById("dish").value,
        ingredients: {
            rice: parseFloat(document.getElementById("rice").value) || 0,
            chicken: parseFloat(document.getElementById("chicken").value) || 0,
            oil: parseFloat(document.getElementById("oil").value) || 0,
            spices: parseFloat(document.getElementById("spices").value) || 0
        }
    };

    const response = await fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    if (result.error) {
        document.getElementById("result").innerHTML = `<p>${result.error}</p>`;
        return;
    }

    let analysisHTML = "";
    for (let key in result.analysis) {
        analysisHTML += `<p>${key}: ${result.analysis[key]}</p>`;
    }

    document.getElementById("result").innerHTML = `
        <h2>⭐ Score: ${result.score}</h2>
        <p>📊 Consistency: ${result.consistency}%</p>
        <h3>🔍 Analysis</h3>
        ${analysisHTML}
        <h3>💡 Suggestions</h3>
        <p>${result.suggestions.join(", ")}</p>
    `;
}