# Systems of Linear Equations — M3 Animation Video

**Student:** Shrungar Maske  
**Course:** M3 — Linear Algebra & Calculus  
**Tool:** Manim Community v0.18+  
**Final video:** `Systems-of-Linear-Equations.mp4`  (1920×1080, 60 fps, ~5:07)

---

## Files in this folder

| File | Purpose |
|------|---------|
| `scene01_hook.py` | Scene 1 — Title card and guiding question |
| `scene02_one_equation.py` | Scene 2 — Explain x + y = 3, rearrange, two points |
| `scene03_two_lines.py` | Scene 3 — Plot both lines, highlight intersection |
| `scene04_algebra.py` | Scene 4 — Solve by substitution, verify |
| `scene05_interpret.py` | Scene 5 — Matrix form Ax = b, three outcomes |
| `scene06_recap.py` | Scene 6 — Takeaway, credits, AI disclosure |
| `voiceover_script.md` | Timed narration script with pause cues |
| `storyboard.pdf` | Six-scene visual storyboard |
| `Systems-of-Linear-Equations.mp4` | **Final exported video (silent)** |
| `README.md` | This file |

---

## How to edit and re-render

### Prerequisites

```zsh
# 1. Install Cairo (needed by Manim)
brew install cairo pkg-config

# 2. Install Manim
pip3 install manim

# 3. Install ffmpeg (needed for concatenation)
brew install ffmpeg
```

### Set the environment variable (once per terminal session)

```zsh
export PKG_CONFIG_PATH="/opt/homebrew/lib/pkgconfig:/opt/homebrew/share/pkgconfig"
```

### Render a single scene (fast preview at low quality)

```zsh
manim -ql scene01_hook.py Scene01Hook
```

Replace `-ql` with `-qh` for 1080p HD.

### Render all scenes at HD

```zsh
cd /path/to/Systems-of-Linear-Equations

for s in "scene01_hook.py:Scene01Hook" \
         "scene02_one_equation.py:Scene02OneEquation" \
         "scene03_two_lines.py:Scene03TwoLines" \
         "scene04_algebra.py:Scene04Algebra" \
         "scene05_interpret.py:Scene05Interpret" \
         "scene06_recap.py:Scene06Recap"; do
  FILE=${s%%:*}; CLASS=${s##*:}
  manim -qh $FILE $CLASS
done
```

### Concatenate into final MP4

```zsh
BASE=media/videos

cat > concat_list.txt << CONCAT
file '$BASE/scene01_hook/1080p60/Scene01Hook.mp4'
file '$BASE/scene02_one_equation/1080p60/Scene02OneEquation.mp4'
file '$BASE/scene03_two_lines/1080p60/Scene03TwoLines.mp4'
file '$BASE/scene04_algebra/1080p60/Scene04Algebra.mp4'
file '$BASE/scene05_interpret/1080p60/Scene05Interpret.mp4'
file '$BASE/scene06_recap/1080p60/Scene06Recap.mp4'
CONCAT

ffmpeg -y -f concat -safe 0 -i concat_list.txt \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p \
  -movflags +faststart \
  Systems-of-Linear-Equations.mp4
```

---

## How to fill in your Student ID

Open `scene01_hook.py` and find this line:

```python
id_line = Text("Student ID: __________", ...)
```

Replace `__________` with your actual ID, then re-render Scene 1 only and re-run the ffmpeg concatenation.

---

## Adding your voice recording

The exported MP4 is silent.  
Once you have recorded your narration using Mac Voice Memos:

```zsh
ffmpeg -i Systems-of-Linear-Equations.mp4 \
       -i your_narration.m4a \
       -c:v copy -c:a aac -shortest \
       Systems-of-Linear-Equations-FINAL.mp4
```

---

## Color reference

| Variable | Hex | Used for |
|----------|-----|---------|
| `GREEN_L` | `#4ade80` | First equation / first line |
| `PINK_L`  | `#f472b6` | Second equation / second line |
| `YELLOW_L`| `#fbbf24` | Intersection point, solutions |
| `BLUE_L`  | `#60a5fa` | Matrix A, headings |
| `ORANGE_L`| `#fb923c` | Vector b, alternating labels |
| `GREY_L`  | `#94a3b8` | Secondary text, notes |
| `WHITE_L` | `#f1f5f9` | Main body text |
| `BG`      | `#0d1117` | Background |

---

## AI Disclosure

Kiro AI was used to scaffold and debug the Manim animation code.  
All mathematical content, narration, and visual design decisions were reviewed and directed by Shrungar Maske.
