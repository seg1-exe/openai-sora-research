# Methodology: turning dream transcriptions into Sora prompts

## Goal
Transform voice memos of dreams into clear, visual, and usable Sora prompts to generate coherent clips.

---

## Overall workflow

1. **Record dreams as audio**
   - One audio file per dream.
   - Ideally with a simple, identifiable name.

2. **Transcribe the voice memos into text**
   - Use a transcription tool (e.g. the OpenAI Audio API).
   - Expected output: one text file per audio file.

3. **Clean the transcription**
   - Fix punctuation.
   - Remove unnecessary repetitions.
   - Keep the exact meaning of the dream.
   - Do not interpret psychologically.

4. **Transform the transcription into visual material**
   - Extract elements that can be shown on screen.
   - Reframe the dream as a scene rather than a spoken narration.

5. **Produce multiple output levels for Sora**
   - A visual summary.
   - A structured scene sheet.
   - A simple Sora prompt.
   - A cinematic Sora prompt.
   - Optionally a 3-shot storyboard.

---

## Key principle

A dream transcription is **not** a good Sora prompt as-is.

The text must be converted into:
- **subject**,
- **setting**,
- **action**,
- **transformation**,
- **mood**,
- **camera**,
- **lighting**,
- **audio**.

In other words:

> raw narration → visual scene → video prompt

---

## Method for transforming a dream

For each cleaned transcription, the following elements are produced.

### 1. Visual summary
Three lines maximum to describe:
- what is seen,
- what is strange or striking,
- the dominant emotion.

### 2. Scene sheet
Structure used:
- **Main subject**
- **Setting**
- **Action**
- **Key element / transformation**
- **Mood**
- **Visual style**
- **Camera**
- **Lighting**
- **Palette**
- **Audio**

### 3. Simple Sora prompt
Goal: obtain a first stable generation.

Characteristics:
- a single strong scene,
- few elements,
- clear central action,
- simple style and camera.

### 4. Cinematic Sora prompt
Goal: enrich the scene.

Characteristics:
- more detailed setting,
- emotional texture,
- camera movement,
- lighting,
- rhythm,
- sound atmosphere.

### 5. 3-shot storyboard
Used if the dream contains several moments.

Format:
- **Shot 1**: setup
- **Shot 2**: pivot / strange element
- **Shot 3**: climactic moment or final emotion

---

## Prompting rules used

### 1. One clip = one strong moment
Avoid cramming the whole dream into a single prompt.

Better to break it into scenes:
- arrival in the setting,
- transformation,
- reaction,
- conclusion.

### 2. Prioritize the visual
A good prompt describes what can be shown on screen:
- places,
- characters,
- gestures,
- objects,
- metamorphoses,
- sounds,
- lighting,
- movement.

### 3. Avoid non-visual abstractions
For example, replace:
- "deep nostalgia"
with:
- "an empty childhood bedroom at sunset, dust in the light".

### 4. Maintain scene coherence
Limit:
- the number of locations,
- the number of characters,
- time period changes,
- overly abrupt action changes.

### 5. Add camera and audio
Prompts were systematically reinforced with:
- shot type,
- camera movement,
- lighting,
- rhythm,
- sound atmosphere.

---

## Standard Sora prompt structure

Recommended order:

1. **Subject**
2. **Setting**
3. **Action**
4. **Mood**
5. **Visual style**
6. **Camera**
7. **Lighting / colors**
8. **Audio**

Example skeleton:

```text
A dreamlike cinematic scene featuring [subject] in [setting].
[Main action or transformation].
Mood: [mood].
Visual style: [style].
Camera: [camera movement / shot type].
Lighting: [lighting].
Color palette: [palette].
Audio: [ambience / sounds].
```

---

## Output format used for each dream

For each transcription submitted, the output produced was:

1. **Visual summary**
2. **Scene sheet**
3. **Simple Sora prompt**
4. **Cinematic Sora prompt**
5. **3-shot storyboard version** if relevant

---

## Example of applied logic

### Cleaned transcription
A group of college friends spends a weekend together, with Drake present as if it were totally normal. At one point, someone plays French rap for him and he loves it.

### Visual reformulation
- Group of friends in a warm apartment
- Drake naturally integrated into the group
- Funny moment when he discovers a French rap track

### Result as a prompt
We do not keep the whole weekend.
We choose **the central moment**:

> Drake is sitting with the group in a student apartment, someone starts playing music on a speaker, Drake listens, smiles, approves the track, and everyone laughs.

---

## Best practices

- Create one folder per dream if needed.
- Keep the cleaned transcription as an archive.
- Create a short version specifically designed for video.
- Start with a simple prompt.
- Enrich it afterward if necessary.
- Break into a storyboard as soon as a dream contains several scenes.

---

## Mistakes to avoid

- Pasting the entire raw transcription into Sora.
- Cramming too many ideas into 10 seconds of clip.
- Describing emotions without translating them visually.
- Forgetting camera movement.
- Forgetting sound.
- Changing location and logic every two sentences.

---

## Recommended workflow for next steps

For each of the 18 dreams:

1. Keep the **cleaned transcription**.
2. Produce a **visual summary**.
3. Fill in the **scene sheet**.
4. Generate a **simple Sora prompt**.
5. Generate a **cinematic Sora prompt**.
6. Add a **storyboard** if the dream is narrative.

---

## Practical use with ChatGPT

Recommended working prompt:

```text
I am going to give you a cleaned transcription of a dream.
Transform it into:
1. a 3-line visual summary,
2. a scene sheet: subject, setting, action, transformation, mood, camera, lighting, palette, audio,
3. a simple Sora prompt,
4. a cinematic Sora prompt,
5. a 3-shot storyboard if the dream lends itself to it.
Keep only what is visually showable on screen. Do not add any psychological analysis.
```

---

## Conclusion

The methodology used rests on a simple idea:

> a dream must be converted into a filmable scene before being given to Sora.

The main work is therefore not just the transcription, but the **translation of the dream into visual and cinematic language**.
