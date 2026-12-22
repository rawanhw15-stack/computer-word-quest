# Computer Word Quest

A whole-class vocabulary game for **Grade 2 ICT (ages 6–7)**. The teacher shows it on the classroom board, the game reads each question aloud, and a chosen student taps the answer.

It teaches the 14 words of the **My Computer Glossary** project, which combines Oxford International Computing Student Book 2, Unit 5 (Creature factsheet: word-processing skills) and Unit 6 (Computers outside school).

![Level menu](screenshots/levels.png)

## Play it

- **Online:** open the GitHub Pages link for this repository (see *Publish with GitHub Pages* below).
- **Offline:** download `index.html` and double-click it. It works in Firefox, Chrome, Edge and Safari, with no internet and no installation.

## The four levels (one per week)

| Level | Week | Words | Question types |
|---|---|---|---|
| 1 · Input or output? | 1 | input device, mouse, keyboard, output device, screen, printer | Sort into Input / Output, picture → word, meaning → word |
| 2 · Name it & join it | 2 | desktop, hardware, cable, wireless connection, laptop | Picture → word, meaning → word |
| 3 · Jobs & touchscreens | 3 | job, tablet, touchscreen | Sort into Input / Output / Both, picture → word, meaning → word |
| 4 · Glossary challenge | 4 | All 14 words | Mixed quiz (use it as the assessment) |

![A question](screenshots/question.png)

## How to use it in class

1. Choose this week's level on the board.
2. The game reads the question aloud. Everyone answers first with an action (push hands = input, pull hands = output).
3. Choose a student to come to the board and tap the answer.
   - **Wrong:** the button shakes and the game says "Not this one. Try again!" The class gives a clue.
   - **Right:** the game praises the class and explains the answer.
4. Press **Next ▶** (or the Space key) when the class is ready.
5. At the end, the class sees its stars (★) and how many answers were right the first time.

![A correct answer](screenshots/correct-answer.png)

Top-bar buttons: **◀ Levels**, **Sound on/off**, **Full screen**.

## Features

- Cute 3D-style cartoon pictures, drawn in code (SVG), so there are no image files to lose.
- Built-in natural recorded voice for every question and answer (54 short MP3 clips stored inside `index.html`).
- Teacher-paced: nothing moves on until the teacher presses Next.
- Big, touch-friendly buttons; minimal reading; meaning questions show pictures on every answer.
- No login, no ads, no tracking, and no student data collected.

## Publish with GitHub Pages

1. Create a new public repository on GitHub, for example `computer-word-quest`.
2. Upload all the files in this folder (keep `index.html` in the top level).
3. Go to **Settings → Pages**, choose **Deploy from a branch**, select the **main** branch and the **/(root)** folder, then **Save**.
4. After about a minute the game is live at `https://<your-username>.github.io/computer-word-quest/`.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole game: pictures, code and voice in one file |
| `screenshots/` | Pictures used in this README |
| `tools/make_voice.py` | Script that made the voice clips (for changing the wording or the voice) |

## Changing the words or the voice

The words, meanings and explanations are in the `W` list near the top of the script in `index.html`.

If you change any wording, make new voice clips so the voice matches the text:

1. Install the tools: `pip install kokoro-onnx soundfile` (you also need `ffmpeg`).
2. Download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases).
3. Edit the text in `tools/make_voice.py`.
4. Run `python tools/make_voice.py af_heart` (or another voice name, such as `bf_emma` for a British voice).
5. Put the new clips into the `AUD` list in `index.html`.

Any line without a clip falls back to the browser's own voice.

## Credits

- Voice clips generated with the [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) text-to-speech model (Apache 2.0), voice `af_heart`.
- Font: [Fredoka](https://fonts.google.com/specimen/Fredoka) (SIL Open Font License), loaded from Google Fonts. Without internet, the game uses a system font.

## License

MIT. See `LICENSE`.
