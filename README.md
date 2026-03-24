# Prompting the Unreal — Recherche Sora / OpenAI

Exploration des capacités de génération vidéo de **Sora (OpenAI)** à travers trois axes de recherche distincts, présentés dans une page web unique.

**Page web :** [https://seg1-exe.github.io/openai-sora-research/](https://seg1-exe.github.io/openai-sora-research/)

---

## Structure du dépôt

```
.
├── index.html              # Page de présentation principale (GitHub Pages)
├── makingoff.mov           # Vidéo making-of du projet
│
├── OpenAI-hiphop/          # Projet 1 — Clip hip-hop années 90
│   ├── hiphop.md           # Prompts utilisés (3 itérations)
│   ├── first.mp4           # Génération 1 : cypher de danse
│   ├── second.mp4          # Génération 2 : montage multi-scènes
│   └── final.mp4           # Génération finale : clips assemblés
│
├── OpenAI-unrealistic/     # Projet 2 — Images irréalistes animées
│   ├── README.md           # Prompts pour chaque vidéo
│   ├── Méthodologie Sora Vidéos Pinterest.md
│   ├── images-ref/         # Images de référence Pinterest
│   └── videos/             # Vidéos générées (cloportes, poisson, licorne,
│                           #   ordinateurs, roads, clouds…)
│
└── OpenAI-reves/           # Projet 3 — Rêves transcrits → vidéos Sora
    ├── README.md           # Méthodologie complète
    ├── main.py             # Script Python (Whisper → transcription)
    ├── prompts.md          # Prompts Sora issus des rêves
    ├── transcriptions/     # Textes transcrits (Drake, JO, US)
    └── videos/             # Vidéos générées (Drake.mp4, JO.mp4, Balade_au_US.mp4)
```

---

## Les trois projets

### 1. Clip hip-hop — `OpenAI-hiphop/`
Génération d'un clip musical old-school années 90 en style 8mm/VHS, avec caméra fisheye, danseurs, lowriders et murals. Trois itérations de prompts progressivement détaillées, du plan unique au montage multi-scènes.

### 2. Images irréalistes animées — `OpenAI-unrealistic/`
Animation de visuels surréalistes à partir d'images de référence Pinterest : cloportes géants dans un jardin onirique, poisson volant en ville, licorne et méduses, ordinateurs sous la neige, routes déformées, nuages glitchés. Chaque vidéo est générée à partir d'un prompt basé sur l'image source.

### 3. Rêves → vidéos Sora — `OpenAI-reves/`
Pipeline complet : enregistrement vocal d'un rêve → transcription automatique (OpenAI Whisper via `main.py`) → reformulation en prompt visuel → génération Sora. Trois rêves traités : Drake avec un groupe d'amis, une balade aux États-Unis, et les Jeux Olympiques.

---

## Technologies utilisées

- **Sora** (OpenAI) — génération vidéo
- **Whisper** (OpenAI Audio API) — transcription vocale
- **Python** — pipeline de transcription (`OpenAI-reves/main.py`)
- **HTML / CSS** — page de présentation statique
