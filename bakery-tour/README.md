# Bakery Tour

An interactive 3D walk through **Aryan Bakery**, a fictional Paris bakery:
- a photoreal dollhouse of the bakery with the roof off, with five live switches (lights, ovens, street lamps, fresh bread, front door);
- click a room and the roof drops on, the camera swoops to the street and walks you in at eye level;
- walk between five stops with W/S or the scroll wheel, look around by dragging or with A/D, follow yourself on a minimap or lift up into a top-down plan;
- tap dots on real products to fill a box with croissants.

One HTML file with inline CSS and JavaScript (WebGL, no framework, no build step). The full site, all its pictures and clips, and the prompt that builds it are in this repository.

<p><img src="docs/cover.jpg" width="820" alt="Bakery Tour: isometric dollhouse of the Aryan Bakery with the roof off"></p>

▶ [See it live on MotionSites](https://motionsites.ai/design/bakery-tour)

## Run it

```bash
git clone https://github.com/Motionsites-AI/bakery-tour.git
cd bakery-tour
python3 -m http.server 8000
```

Then open http://localhost:8000. It needs a local server (not a double-clicked file), because the clips are read frame by frame.

## Build your own with an agent

Open Claude Code, Codex or Cursor in an empty folder and say:

> Read https://github.com/Motionsites-AI/bakery-tour/blob/main/PROMPT.md and follow it.

Swap in your own shop, rooms and photos and you get the same tour of your place.

## What's inside

| | |
|---|---|
| `index.html` | The finished site |
| `PROMPT.md` | The prompt that builds it, with every size, colour, timing and asset spelled out |
| `assets/` | Room photos as WebP in 3072, 1920 and 900 px widths, and the walk-in clips (MP4) |
| `docs/cover.jpg` | The picture above |

The only outside script is [mp4box.js](https://github.com/gpac/mp4box.js) 0.5.2, loaded from unpkg inside a worker.

## More like this

Bakery Tour is one of 1,000+ prompts, 3D sites and templates on [MotionSites](https://motionsites.ai).

## License

MIT, code and pictures included.
