# Méthodologie de production des vidéos Sora 2 à partir d’images de référence

## Contexte

Pour produire ces vidéos, nous avons utilisé **des images de référence trouvées sur Pinterest** comme point de départ visuel.  
L’objectif n’était pas de recréer une scène totalement nouvelle, mais de **préserver l’identité forte de chaque image** tout en y ajoutant un mouvement précis, lent et cohérent avec son atmosphère.

Cette méthode a été pensée pour obtenir des résultats **surréalistes, lisibles et contrôlés** dans Sora 2, sans perdre la composition, l’étrangeté ou la poésie des images d’origine.

---

## Principe général

La logique employée a été la suivante :

1. **Sélectionner une image forte visuellement**  
   Les images choisies sur Pinterest avaient déjà une identité marquée : ambiance étrange, composition claire, palette cohérente, sujet central fort.

2. **Identifier ce qui doit absolument rester stable**  
   Avant d’écrire un prompt, nous avons déterminé :
   - la composition à conserver
   - l’atmosphère à préserver
   - le point de vue caméra
   - les éléments qui doivent rester fixes
   - les seuls éléments à animer

3. **Définir un mouvement minimal mais expressif**  
   Au lieu de demander une animation complexe, nous avons privilégié :
   - des déplacements lents
   - des micro-mouvements crédibles
   - une caméra fixe ou presque fixe
   - une évolution simple, lisible, hypnotique

4. **Écrire un prompt très contraint**  
   Chaque prompt précise :
   - ce que Sora doit conserver
   - ce qui doit bouger
   - comment cela doit bouger
   - ce qu’il ne faut surtout pas ajouter ou transformer

5. **Itérer par renforcement du prompt**  
   Quand un résultat n’était pas assez fort, nous n’avons pas changé toute l’idée ; nous avons seulement renforcé certains axes :
   - plus de glitch
   - mouvement plus lent
   - caméra plus fixe
   - séparation plus nette entre deux univers
   - comportement plus naturel d’un sujet

---

## Étapes détaillées

## 1. Choix des images de référence

Nous avons choisi sur Pinterest des images qui possédaient déjà au moins l’un de ces critères :

- une image immédiatement lisible
- une atmosphère singulière
- une idée visuelle forte
- une composition simple à préserver
- un contraste entre normalité et étrangeté

Exemples rencontrés dans notre travail :
- animaux ou poissons dans des contextes impossibles
- paysages ou architectures déformés
- scènes froides, liminales, médicales ou hivernales
- ambiances glitchées ou photographiquement instables

---

## 2. Analyse de chaque image avant écriture du prompt

Pour chaque image, nous avons découpé l’analyse en 5 questions :

### a. Quel est le sujet principal ?
Exemples :
- un banc de poissons
- des ordinateurs dans la neige
- des méduses dans une forêt
- une route déformée
- un ciel glitché

### b. Quelle est l’atmosphère dominante ?
Exemples :
- étrange
- froide
- surréaliste
- calme
- inquiétante
- onirique
- liminale

### c. Quel est le mouvement idéal ?
Nous avons presque toujours choisi un mouvement :
- lent
- répétitif
- naturel dans son rythme
- compatible avec l’image fixe de départ

### d. Que faut-il absolument garder ?
Exemples :
- le cadrage d’origine
- la lumière
- la géométrie
- le caractère photographique
- la séparation entre deux scènes dans la même image

### e. Qu’est-ce qu’il faut empêcher ?
Exemples :
- ajout de nouveaux personnages
- mouvements brusques
- morphing incontrôlé
- déformation des sujets
- changements de décor
- panique ou chaos inutile

---

## 3. Construction de la structure de prompt

Nos prompts ont été construits presque toujours selon la même structure.

## Structure type

### 1. Référence à l’image
Nous demandons d’utiliser l’image importée comme référence principale et d’en préserver :
- la composition
- la lumière
- les couleurs
- l’ambiance
- la disposition des éléments

### 2. Description synthétique de la scène
On reformule clairement ce que l’on voit pour verrouiller la lecture de Sora.

### 3. Caméra
Très important : nous avons souvent imposé une caméra :
- **complètement fixe**
- ou avec un **très léger drift**
- sans cut
- sans zoom
- sans pan ni tilt

Cela permet de préserver la force de l’image d’origine et d’éviter que Sora "réinvente" trop la scène.

### 4. Motion
Nous listons précisément les mouvements attendus :
- qui bouge ?
- à quelle vitesse ?
- de quelle manière ?
- avec quelle intensité ?

### 5. Style / lumière / mood
Nous ajoutons ensuite des mots-clés de rendu :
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

### 6. Contraintes négatives
Enfin, nous terminons souvent par une série d’interdictions :
- no cuts
- no camera shake
- no new objects
- no deformation
- no extra limbs
- no text
- no panic
- no chaos

Ces contraintes servent à empêcher les dérives les plus fréquentes.

---

## 4. Principes créatifs employés

## A. Préserver l’étrangeté au lieu de la surjouer

Nous avons évité les animations trop spectaculaires.  
Le but était que la vidéo reste **étrange mais crédible dans sa logique interne**.

Exemples :
- les poissons se déplacent comme s’ils étaient réellement dans l’eau
- les méduses flottent doucement, presque naturellement
- les voitures roulent normalement sur une route pourtant impossible
- les écrans d’ordinateurs s’allument un à un, lentement

Le contraste entre **mouvement normal** et **situation impossible** crée la force poétique de ces vidéos.

---

## B. Favoriser la lenteur

La lenteur a été un axe central.

Pourquoi ?
- elle conserve l’atmosphère de l’image
- elle réduit les artefacts
- elle rend le surréalisme plus convaincant
- elle aide Sora à ne pas trop transformer la scène

Nous avons souvent demandé :
- slow movement
- gentle drift
- subtle motion
- calm pacing
- contemplative rhythm

---

## C. Verrouiller le cadre

Quand l’image avait une composition forte, nous avons privilégié :
- **caméra fixe**
- **plan large**
- **cadrage inchangé**

Cela a été particulièrement utile pour :
- les bancs de poissons dans une pièce
- les ordinateurs dans la neige
- le ciel glitché
- les univers en diptyque

---

## D. Faire bouger peu d’éléments à la fois

Nous n’avons pas demandé que tout s’anime en même temps.  
Nous avons choisi un nombre réduit d’éléments actifs :

- sujet principal
- éventuellement un léger mouvement d’arrière-plan
- parfois une lumière, une fumée, un brouillard ou des rideaux

Cette méthode garde l’image lisible.

---

## E. Traiter le glitch comme un comportement localisé

Quand nous avons travaillé sur les images glitchées, nous avons précisé que le glitch devait :
- affecter surtout le ciel ou les nuages
- rester intégré à la matière visuelle
- ne pas devenir un bug plein écran
- se manifester par bandes, déchirures, smears horizontaux

Autrement dit, le glitch a été pensé comme **un phénomène du monde représenté**, pas comme une erreur générique de rendu.

---

## 5. Cas particuliers utilisés dans notre méthode

## a. Caméra fixe + sujet mobile
Exemples :
- poissons qui nagent dans une chambre
- nuages qui passent avec glitch
- ordinateurs qui s’allument un à un

Cette formule fonctionne très bien pour conserver l’impact d’une image forte.

## b. Monde impossible + comportement ordinaire
Exemples :
- poisson géant dans la ville
- voitures sur route déformée
- méduses en forêt

Ici, nous avons demandé que le sujet ou les personnages se comportent **comme si l’impossible était normal**.

## c. Deux univers distincts dans une seule image
Dans le cas du diptyque méduses/licorne, nous avons formulé explicitement que :
- le haut et le bas sont deux réalités séparées
- il ne faut pas de fusion
- il ne faut pas de transition
- chaque moitié a son propre mouvement

Cela permet d’éviter que Sora mélange les scènes.

## d. Animation progressive
Pour les ordinateurs dans la neige, nous avons demandé une progression :
- allumage un par un
- rythme irrégulier
- apparition graduelle des erreurs écran

Cette logique narrative simple aide à créer un plan vivant sans casser l’ambiance.

---

## 6. Méthode d’itération

Notre méthode d’itération a consisté à modifier **un seul paramètre créatif à la fois**.

Exemples :
- ajouter plus de glitch
- faire bouger les nuages de droite à gauche
- rendre le mouvement des poissons plus naturel
- renforcer la fixité de la caméra
- accentuer le caractère contemplatif

C’est important, car si l’on change trop de choses d’un coup, on perd le contrôle du résultat.

---

## 7. Formule de prompt réutilisable

Voici la formule générale utilisée :

```md
Use the uploaded image as the main visual reference and preserve the original composition, lighting, and atmosphere.

[Description claire de la scène]

Camera:
[caméra fixe / léger mouvement / sans cuts]

Motion:
[liste précise des éléments qui bougent]

Style:
[mots-clés esthétiques]

Lighting:
[type de lumière]

Mood:
[atmosphère émotionnelle]

Important:
[preserve composition]
[no cuts]
[no new objects]
[no deformation]
[no camera shake]
```

---

## 8. Pourquoi cette méthode fonctionne

Cette méthodologie fonctionne bien car elle repose sur un équilibre entre :

- **fidélité à l’image de départ**
- **mouvement minimal mais significatif**
- **contrôle fort du cadre**
- **restrictions explicites**
- **itération ciblée**

En pratique, cela aide à obtenir des vidéos qui ressemblent à :
- des images fixes qui se réveillent
- des rêves lents
- des anomalies visuelles crédibles
- des scènes impossibles mais calmes

---

## 9. Limites et vigilance

### a. Pinterest comme source de référence
Les images ont été trouvées sur Pinterest, donc Pinterest a servi ici de **source d’inspiration visuelle**.  
Avant toute diffusion publique ou usage commercial, il faut vérifier :
- l’origine réelle des images
- les droits d’auteur associés
- les éventuelles restrictions d’usage

### b. Risque de dérive de génération
Même avec un prompt précis, Sora peut :
- ajouter des éléments
- modifier la composition
- exagérer le mouvement
- transformer l’ambiance

D’où l’importance :
- d’écrire des contraintes négatives
- de garder une animation simple
- d’itérer progressivement

---

## 10. Conclusion

La méthodologie employée repose sur une idée simple :  
**partir d’images très fortes trouvées sur Pinterest, analyser leur logique visuelle, puis demander à Sora 2 de n’animer qu’un petit nombre d’éléments, de façon lente, précise et cohérente avec l’atmosphère d’origine.**

Nous n’avons pas cherché à transformer complètement les images.  
Nous avons cherché à **les activer**, à leur donner un souffle, un comportement ou une anomalie temporelle, tout en respectant ce qui faisait déjà leur puissance visuelle.

C’est cette combinaison entre :
- image de départ forte,
- mouvement minimal,
- cadre verrouillé,
- prompt structuré,
- et itérations ciblées,

qui constitue la méthodologie utilisée pour produire ces vidéos.

---

## Checklist pratique

Avant de lancer une génération Sora 2, vérifier :

- image de référence bien choisie
- sujet principal identifié
- atmosphère clairement définie
- caméra verrouillée si nécessaire
- mouvement principal simple
- pas trop d’éléments animés à la fois
- contraintes négatives présentes
- consignes de conservation de composition bien explicites
- logique de la scène clairement formulée
- droits d’usage de l’image de référence vérifiés si publication prévue
