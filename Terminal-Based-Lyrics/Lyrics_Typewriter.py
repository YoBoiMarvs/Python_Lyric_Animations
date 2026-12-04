import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import sys
import time
import pygame

# ==============================================================================
# EDIT ONLY THIS TOP SECTION (BEGINNER SETUP GUIDE)
# ==============================================================================
# 0. REQUIREMENTS & SETUP HELP:
#    - (Python 3.12 is recommended so that Pygame is available).
#    - Need help installing Python or Pygame? Search YouTube for a quick
#      tutorial on installing them.
#
# 1. WHERE TO PUT FILES:
#    - Put this .py file and your audio file (e.g., .mp3 or .wav) in the
#      EXACT SAME FOLDER.
#    - Match the exact filename and extension in AUDIO_FILE below
#      (example: if your file is "song.mp3", write "song.mp3").
#
# 2. GETTING & CUTTING YOUR AUDIO:
#    - Use an audio file you already have or export/download from a standard
#      or browser audio tool.
#    - Need to trim a specific part/chorus of your audio? You can use free
#      browser-based audio trimmers like MP3 Cutter or Clideo, download the
#      cut clip, and place it in the same folder as this .py file.
#
# 3. LYRICS & WORD DELAYS:
#    - Each entry is: "Lyric line": [delay_before_word_1, delay_before_word_2, ...]
#    - Put one delay number per word in the line (in seconds; e.g. 0.5, 0.1, 0).
#    - Use "" with a delay like [1.5] if you want a pause line between lines.
#
# 4. FORMATTING RULES:
#    - Put "quotes" around text and filenames (e.g., "yoursong.mp3", "Hello world").
#    - Do NOT put quotes around numbers (e.g., 0.075, 1.5, 0.1). Use a dot (.)
#      for decimals, not a comma.
#    - Separate dictionary entries with commas (,).
# ==============================================================================

# --- A. AUDIO FILE ---
AUDIO_FILE = "yoursong.mp3"

# --- B. TYPING SPEED ---
CHAR_DELAY = 0.075    # Lower = faster typing per character (in seconds)

# --- C. LYRICS & WORD DELAYS: "Lyric line": [word_1_delay, word_2_delay, ...] ---
LYRICS = {
    "First lyric line goes right here": [1.0, 0.2, 0.3, 0.1, 0.1],
    "Second lyric line goes here": [0.5, 0.2, 0.3, 0.2],
    "": [1.0],
    "Third lyric line adjusts to your timing": [1.0, 0.1, 0.2, 0.2, 0.3, 0.1],
}


# ==============================================================================
# WARNING: NO NEED TO EDIT BELOW THIS LINE!
# Only edit the top section above to customize your song, lyrics, and timing.
# Editing the code below can break how the audio or terminal output runs—only
# change it if you know what you're doing or want to learn how it works.
# ==============================================================================
def type_line(line, delays, char_delay):
    # Split the line into words and pause before each word based on its delay
    words = line.split()
    for i, word in enumerate(words):
        if i < len(delays):
            time.sleep(delays[i])
        # Print each character one by one and flush immediately to the terminal
        for char in word:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(char_delay)
        sys.stdout.write(" ")
        sys.stdout.flush()
    # Handle any extra delays (such as pause lines like "")
    for extra_delay in delays[len(words):]:
        time.sleep(extra_delay)
    print()


def run_terminal_lyrics():
    # Initialize audio playback and run through each lyric line in order
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play()
    print()

    for line, word_delays in LYRICS.items():
        type_line(line, word_delays, CHAR_DELAY)

    print()


if __name__ == "__main__":
    run_terminal_lyrics()
