import React from "react";

const CSS = `
.shiny-text {
  display: inline-block;
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
  background-size: 200% 100%;
  background-position: 150% 0;
}
.shiny-text.loop { animation: shiny-sweep var(--shiny-speed) linear infinite; }
.shiny-text.hover:hover { animation: shiny-sweep var(--shiny-speed) linear infinite; }
@keyframes shiny-sweep {
  from { background-position: 150% 0; }
  to { background-position: -50% 0; }
}
@media (prefers-reduced-motion: reduce) {
  .shiny-text { animation: none !important; }
}
`;

export default function ShinyText({
  text,
  color = "#b5b5b5",
  shineColor = "#ffffff",
  speed = 2,        // seconds per sweep
  shineWidth = 40,  // percent of the text width
  softness = 0.8,   // 0 = hard edge, 1 = fully soft
  trigger = "loop", // "loop" or "hover"
}) {
  const half = shineWidth / 4; // the gradient is twice as wide as the text
  const core = half * (1 - softness);
  const background = `linear-gradient(110deg, ${color} ${50 - half}%, ${shineColor} ${50 - core}%, ${shineColor} ${50 + core}%, ${color} ${50 + half}%)`;

  return (
    <>
      <style>{CSS}</style>
      <span className={`shiny-text ${trigger}`} style={{ backgroundImage: background, "--shiny-speed": `${speed}s` }}>
        {text}
      </span>
    </>
  );
}
