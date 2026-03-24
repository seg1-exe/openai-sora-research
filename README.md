# Prompting the Unreal — Sora / OpenAI Research

Exploration of **Sora (OpenAI)**'s video generation capabilities through three distinct research directions, presented in a single web page.

**Web page:** [https://seg1-exe.github.io/openai-sora-research/](https://seg1-exe.github.io/openai-sora-research/)

---

## Repository structure

```
.
├── index.html              # Main presentation page (GitHub Pages)
├── makingoff.mov           # Project making-of video
│
├── OpenAI-hiphop/          # Project 1 — 90s hip-hop music video
│   ├── hiphop.md           # Prompts used (3 iterations)
│   ├── first.mp4           # Generation 1: dance cypher
│   ├── second.mp4          # Generation 2: multi-scene edit
│   └── final.mp4           # Final generation: assembled clips
│
├── OpenAI-unrealistic/     # Project 2 — Animated surrealist visuals
│   ├── README.md           # Prompts for each video
│   ├── Méthodologie Sora Vidéos Pinterest.md
│   ├── images-ref/         # Pinterest reference images
│   └── videos/             # Generated videos (woodlice, fish, unicorn,
│                           #   computers, roads, clouds…)
│
└── OpenAI-reves/           # Project 3 — Transcribed dreams → Sora videos
    ├── README.md           # Full methodology
    ├── main.py             # Python script (Whisper → transcription)
    ├── prompts.md          # Sora prompts derived from dreams
    ├── transcriptions/     # Transcribed texts (Drake, JO, US)
    └── videos/             # Generated videos (Drake.mp4, JO.mp4, Balade_au_US.mp4)
```

---

## The three projects

### 1. Hip-hop music video — `OpenAI-hiphop/`
Generation of an old-school 90s music video in 8mm/VHS style, featuring a fisheye camera, dancers, lowriders, and murals. Three progressively detailed prompt iterations, from a single shot to a full multi-scene edit.

### 2. Animated surrealist visuals — `OpenAI-unrealistic/`
Animation of surrealist visuals from Pinterest reference images: giant woodlice in a dreamlike garden, a fish flying over the city, a unicorn and jellyfish, computers in the snow, warped roads, glitched clouds. Each video is generated from a prompt based on the source image.

### 3. Dreams → Sora videos — `OpenAI-reves/`
Full pipeline: voice recording of a dream → automatic transcription (OpenAI Whisper via `main.py`) → reformulation into a visual prompt → Sora generation. Three dreams processed: Drake with a group of friends, a road trip across the United States, and the Olympic Games.

---

## Technologies used

- **Sora** (OpenAI) — video generation
- **Whisper** (OpenAI Audio API) — speech transcription
- **Python** — transcription pipeline (`OpenAI-reves/main.py`)
- **HTML / CSS** — static presentation page
