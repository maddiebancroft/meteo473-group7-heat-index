
"use strict";

// All 40 forecast hours from F006 to F240
const hours = Array.from(
    { length: 40 },
    (_, i) => (i + 1) * 6
);

// GFS initialization times and image locations
const cases = {

    primary: {
        name: "Primary Heat Wave",
        initialization: "2025-06-24T00:00:00Z",
        folder: ""
    },

    high: {
        name: "High-End Heat Case",
        initialization: "2025-07-29T00:00:00Z",
        folder: "high/high/"
    },

    low: {
        name: "Low-End Heat Case",
        initialization: "2025-08-01T00:00:00Z",
        folder: "low/low/"
    }

};

// Connect JavaScript to the HTML elements
const caseSelect = document.getElementById("case-select");
const slider = document.getElementById("lead-slider");
const image = document.getElementById("plot");
const hourLabel = document.getElementById("hour-label");
const caption = document.getElementById("plot-caption");
const error = document.getElementById("load-error");
const prev = document.getElementById("prev");
const next = document.getElementById("next");

function updateFrame(index) {

    // Prevent selection of invalid forecast hours
    const position = Math.max(
        0, Math.min(hours.length - 1, Number(index))
    );

    const hour = hours[position];
    const code = `F${String(hour).padStart(3, "0")}`;

    // Get the selected forecast case
    const selectedCase = cases[caseSelect.value];
    const initialization = new Date(selectedCase.initialization);

    // Calculate forecast valid time
    const validTime = new Date(
        initialization.getTime() + hour * 60 * 60 * 1000
    );

    const validLabel = validTime.toISOString()
        .slice(0, 16).replace("T", " ") + " UTC";

    // Update the slider and forecast hour label
    slider.value = String(position);
    hourLabel.textContent = `Forecast hour ${code}`;
    slider.setAttribute("aria-valuetext", `${hour} hours`);

    // Display the corresponding MS2 image
    image.alt = `Outdoor Heat Threat Index map for ${code},
        valid ${validLabel}. Higher scores indicate
        greater potential for outdoor heat stress.`;

    caption.textContent =
        `${selectedCase.name}. Historical GFS forecast
        initialized ${selectedCase.initialization.slice(0, 10)}
        at 00 UTC. Forecast hour ${code}.
        Valid: ${validLabel}.
        Index values range from 0 to 100, with higher
        values indicating greater potential heat threat.`;

    error.hidden = true;

    image.src =
        `${selectedCase.folder}threat_${String(hour).padStart(3, "0")}.png`;

    // Disable buttons at the first and last forecast hours
    prev.disabled = position === 0;
    next.disabled = position === hours.length - 1;
}

// Configure the slider
slider.min = "0";
slider.max = String(hours.length - 1);
slider.step = "1";

// Respond to user interactions
caseSelect.addEventListener("change", () =>
    updateFrame(0)
);

slider.addEventListener("input", () =>
    updateFrame(slider.value)
);

prev.addEventListener("click", () =>
    updateFrame(Number(slider.value) - 1)
);

next.addEventListener("click", () =>
    updateFrame(Number(slider.value) + 1)
);

// Display an error if an image is missing
image.addEventListener("error", () => {
    error.hidden = false;
    error.textContent = "This forecast image is unavailable.";
});

image.addEventListener("load", () => {
    error.hidden = true;
});

// Display the first forecast image
updateFrame(0);
