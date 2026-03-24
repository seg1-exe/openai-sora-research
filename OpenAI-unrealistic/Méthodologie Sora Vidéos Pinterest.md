# Methodology for producing Sora 2 videos from reference images

## Context

To produce these videos, we used **reference images found on Pinterest** as our visual starting point.
The goal was not to recreate an entirely new scene, but to **preserve the strong identity of each image** while adding precise, slow movement that is consistent with its atmosphere.

This approach was designed to achieve **surrealist, readable, and controlled results** in Sora 2, without losing the composition, strangeness, or poetry of the original images.

---

## General principle

The logic we followed was:

1. **Select a visually strong image**
   The images chosen on Pinterest already had a distinctive identity: strange atmosphere, clear composition, consistent palette, strong central subject.

2. **Identify what must absolutely remain stable**
   Before writing a prompt, we determined:
   - the composition to preserve
   - the atmosphere to maintain
   - the camera point of view
   - the elements that must stay fixed
   - the only elements to animate

3. **Define minimal but expressive movement**
   Instead of requesting complex animation, we favored:
   - slow displacements
   - credible micro-movements
   - a fixed or near-fixed camera
   - simple, readable, hypnotic evolution

4. **Write a highly constrained prompt**
   Each prompt specifies:
   - what Sora must preserve
   - what should move
   - how it should move
   - what must not be added or transformed

5. **Iterate by reinforcing the prompt**
   When a result was not strong enough, we did not change the whole idea; we only reinforced certain axes:
   - more glitch
   - slower movement
   - more fixed camera
   - cleaner separation between two worlds
   - more natural behavior of a subject

---

## Detailed steps

## 1. Choosing reference images

We selected images on Pinterest that already had at least one of these criteria:

- immediately readable
- singular atmosphere
- strong visual idea
- simple composition to preserve
- contrast between normality and strangeness

Examples encountered in our work:
- animals or fish in impossible contexts
- distorted landscapes or architectures
- cold, liminal, medical, or wintry scenes
- glitched or photographically unstable atmospheres

---

## 2. Analyzing each image before writing the prompt

For each image, we broke the analysis into 5 questions:

### a. What is the main subject?
Examples:
- a school of fish
- computers in the snow
- jellyfish in a forest
- a warped road
- a glitched sky

### b. What is the dominant atmosphere?
Examples:
- strange
- cold
- surrealist
- calm
- unsettling
- dreamlike
- liminal

### c. What is the ideal movement?
We almost always chose movement that was:
- slow
- repetitive
- natural in its rhythm
- compatible with the original still image

### d. What must absolutely be kept?
Examples:
- the original framing
- the lighting
- the geometry
- the photographic quality
- the separation between two scenes in the same image

### e. What must be prevented?
Examples:
- addition of new characters
- sudden movements
- uncontrolled morphing
- deformation of subjects
- set changes
- unnecessary panic or chaos

---

## 3. Building the prompt structure

Our prompts were built almost always following the same structure.

## Standard structure

### 1. Image reference
We ask to use the uploaded image as the main visual reference and to preserve:
- the composition
- the lighting
- the colors
- the atmosphere
- the arrangement of elements

### 2. Synthetic scene description
We clearly restate what we see in order to lock in Sora's reading of the scene.

### 3. Camera
Very important: we often imposed a camera that was:
- **completely fixed**
- or with a **very slight drift**
- no cuts
- no zoom
- no pan or tilt

This preserves the strength of the original image and prevents Sora from "reinventing" the scene too much.

### 4. Motion
We list precisely the expected movements:
- who moves?
- at what speed?
- in what manner?
- with what intensity?

### 5. Style / lighting / mood
We then add rendering keywords:
- surreal realism
- dreamlike
- eerie
- liminal
- cinematic
- soft-focus
- cold blue light
- foggy
- uncanny
- poetic

### 6. Negative constraints
Finally, we often end with a series of prohibitions:
- no cuts
- no camera shake
- no new objects
- no deformation
- no extra limbs
- no text
- no panic
- no chaos

These constraints serve to prevent the most common drifts.

---

## 4. Creative principles used

## A. Preserve the strangeness instead of overplaying it

We avoided overly spectacular animations.
The goal was for the video to remain **strange but credible in its internal logic**.

Examples:
- fish move as if they were really in water
- jellyfish float gently, almost naturally
- cars drive normally on an otherwise impossible road
- computer screens turn on one by one, slowly

The contrast between **normal movement** and **impossible situation** creates the poetic power of these videos.

---

## B. Favor slowness

Slowness was a central axis.

Why?
- it preserves the image's atmosphere
- it reduces artifacts
- it makes surrealism more convincing
- it helps Sora avoid transforming the scene too much

We often requested:
- slow movement
- gentle drift
- subtle motion
- calm pacing
- contemplative rhythm

---

## C. Lock the frame

When an image had a strong composition, we favored:
- **fixed camera**
- **wide shot**
- **unchanged framing**

This was particularly useful for:
- schools of fish in a room
- computers in the snow
- the glitched sky
- diptych worlds

---

## D. Move few elements at a time

We did not ask for everything to animate at once.
We chose a limited number of active elements:

- main subject
- possibly a slight background movement
- sometimes light, smoke, fog, or curtains

This approach keeps the image readable.

---

## E. Treat glitch as a localized behavior

When we worked on glitched images, we specified that the glitch should:
- mainly affect the sky or clouds
- remain integrated into the visual material
- not become a full-screen bug
- manifest as bands, tears, horizontal smears

In other words, the glitch was conceived as **a phenomenon of the represented world**, not as a generic rendering error.

---

## 5. Special cases used in our method

## a. Fixed camera + moving subject
Examples:
- fish swimming in a room
- clouds passing with glitch
- computers turning on one by one

This formula works very well to preserve the impact of a strong image.

## b. Impossible world + ordinary behavior
Examples:
- giant fish in the city
- cars on a warped road
- jellyfish in a forest

Here, we asked for the subject or characters to behave **as if the impossible were normal**.

## c. Two distinct worlds in a single image
In the case of the jellyfish/unicorn diptych, we explicitly stated that:
- the top and bottom are two separate realities
- there should be no merging
- there should be no transition
- each half has its own movement

This prevents Sora from mixing the scenes.

## d. Progressive animation
For the computers in the snow, we requested a progression:
- turning on one by one
- irregular rhythm
- gradual appearance of screen errors

This simple narrative logic helps create a living shot without breaking the atmosphere.

---

## 6. Iteration method

Our iteration method consisted of modifying **one creative parameter at a time**.

Examples:
- add more glitch
- make the clouds move from right to left
- make the fish movement more natural
- reinforce camera fixity
- accentuate the contemplative quality

This is important, because if too many things are changed at once, control over the result is lost.

---

## 7. Reusable prompt formula

Here is the general formula used:

```md
Use the uploaded image as the main visual reference and preserve the original composition, lighting, and atmosphere.

[Clear description of the scene]

Camera:
[fixed camera / slight movement / no cuts]

Motion:
[precise list of elements that move]

Style:
[aesthetic keywords]

Lighting:
[type of lighting]

Mood:
[emotional atmosphere]

Important:
[preserve composition]
[no cuts]
[no new objects]
[no deformation]
[no camera shake]
```

---

## 8. Why this method works

This methodology works well because it rests on a balance between:

- **fidelity to the original image**
- **minimal but meaningful movement**
- **strong frame control**
- **explicit restrictions**
- **targeted iteration**

In practice, this helps produce videos that resemble:
- still images waking up
- slow dreams
- credible visual anomalies
- impossible but calm scenes

---

## 9. Limits and cautions

### a. Pinterest as a reference source
The images were found on Pinterest, which served here as a **visual inspiration source**.
Before any public distribution or commercial use, it is necessary to verify:
- the actual origin of the images
- the associated copyrights
- any usage restrictions

### b. Risk of generation drift
Even with a precise prompt, Sora may:
- add elements
- modify the composition
- exaggerate movement
- transform the atmosphere

Hence the importance of:
- writing negative constraints
- keeping animation simple
- iterating progressively

---

## 10. Conclusion

The methodology used rests on a simple idea:
**start from very strong images found on Pinterest, analyze their visual logic, then ask Sora 2 to animate only a small number of elements, slowly, precisely, and consistently with the original atmosphere.**

We did not seek to completely transform the images.
We sought to **activate them**, to give them a breath, a behavior, or a temporal anomaly, while respecting what already made them visually powerful.

It is this combination of:
- strong source image,
- minimal movement,
- locked frame,
- structured prompt,
- and targeted iterations,

that constitutes the methodology used to produce these videos.

---

## Practical checklist

Before launching a Sora 2 generation, verify:

- reference image well chosen
- main subject identified
- atmosphere clearly defined
- camera locked if necessary
- main movement simple
- not too many animated elements at once
- negative constraints present
- composition preservation instructions clearly explicit
- scene logic clearly stated
- usage rights of reference image verified if publication is planned
