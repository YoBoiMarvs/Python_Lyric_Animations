import time
import tkinter as tk
import pygame

# ==============================================================================
# EDIT ONLY THIS TOP SECTION (BEGINNER SETUP GUIDE)
# ==============================================================================
# 0. REQUIREMENTS & SETUP HELP:
#    - (Python 3.12 is recommended so that Pygame is available).
#    - Need help installing Python/Tkinter/Pygame? Search YouTube for a quick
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
# 3. LYRICS & TIMING:
#    - You type your own lyrics and set the start time (in seconds) for each line.
#    - Start counting seconds from when the audio starts playing (0 = right away,
#      2.5 = 2.5 seconds in).
#
# 4. FORMATTING RULES:
#    - Put "quotes" around text and color names (e.g., "yoursong.mp3", "white").
#    - Use ONE consistent color format—simple color names like "white" and
#      "black" are easiest and safest for beginners.
#    - Do NOT put quotes around numbers (e.g., 25, 150, 3.5). Use a dot (.)
#      for decimals, not a comma.
#    - True and False must start with a capital letter.
# ==============================================================================

# --- A. AUDIO FILE ---
AUDIO_FILE = "yoursong.mp3"

# --- B. LYRICS & TIMING: (seconds before the lyric card shows up, "Lyric line") ---
LYRICS = [
    (0, "First lyric line goes here"),
    (2, "Second lyric line goes here"),
    (3.5, "Third lyric line—adjust seconds to match your audio"),
    (6, "Fourth lyric line—add or remove lines as needed"),
]

# --- C. SPEEDS & SPACING ---
TYPE_SPEED_MS = 25    # Lower = faster typing of lyrics (in milliseconds; e.g. 15-25 is fast)
RISE_SPEED = 150      # Higher = faster upward float (pixels per second)
GAP = 40              # Vertical gap between cards (in pixels)

# --- D. BOX & FONT ---
BOX_W, BOX_H = 350, 300
FONT = ("Helvetica", 25, "bold")

# --- E. COLORS & FLIPPING ---
# Set A (FLIP_A_BG, FLIP_A_FG) is the DEFAULT color pair (background & text)
# and is ALSO used whenever ENABLE_FLIP is set to False.
# Set B (FLIP_B_BG, FLIP_B_FG) is the SECOND color pair (background & text)
# that active cards flip into when ENABLE_FLIP is set to True.
ENABLE_FLIP = True    # True = flip between Set A and Set B | False = use Set A default color
FLIP_MS = 150         # Lower = faster flipping speed (in milliseconds)

FLIP_A_BG = "white"   # Set A (default): card background color
FLIP_A_FG = "black"   # Set A (default): card text color

FLIP_B_BG = "black"   # Set B (flip state): card background color
FLIP_B_FG = "white"   # Set B (flip state): card text color


# ==============================================================================
# WARNING: NO NEED TO EDIT BELOW THIS LINE!
# Only edit the top section above to customize your song, lyrics, and style.
# Editing the code below can break how the windows, timer, or audio run—only
# change it if you know what you're doing or want to learn how it works.
# ==============================================================================
class LyricCard:
    def __init__(self, parent, text, x, y):
        # Store lyric text, typing progress, and floating coordinates
        self.full_text = text
        self.typewriter_index = 0
        self.x = float(x)
        self.y = float(y)
        self.flip_state = False

        # Create a borderless floating window that stays on top using Set A default colors
        self.win = tk.Toplevel(parent)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)
        self.win.configure(bg=FLIP_A_BG)
        self.win.geometry(f"{BOX_W}x{BOX_H}+{int(self.x)}+{int(self.y)}")

        # Create and place the text label inside the card
        self.label = tk.Label(
            self.win,
            text="",
            font=FONT,
            bg=FLIP_A_BG,
            fg=FLIP_A_FG,
            wraplength=BOX_W - 25,
            justify="center",
        )
        self.label.pack(expand=True, fill="both", padx=15, pady=15)
        self.typewriter()

    def typewriter(self):
        # Stop if the card window was already closed
        if not self.win.winfo_exists():
            return
        # Type out one character at a time
        if self.typewriter_index <= len(self.full_text):
            self.label.config(text=self.full_text[: self.typewriter_index])
            self.typewriter_index += 1
            self.win.after(TYPE_SPEED_MS, self.typewriter)

    def rise(self, dy):
        # Move the card upward on screen
        self.y -= dy
        self.win.geometry(f"{BOX_W}x{BOX_H}+{int(self.x)}+{int(self.y)}")

    def is_offscreen(self):
        # Check if the card has moved past the top edge
        return self.y + BOX_H < -50

    def destroy(self):
        # Safely close the card window and free resources
        try:
            self.win.destroy()
        except tk.TclError:
            pass


class LyricFloatApp:
    def __init__(self, root):
        # Save screen size and initialize flip and animation state
        self.root = root
        self.screen_w = root.winfo_screenwidth()
        self.screen_h = root.winfo_screenheight()
        self.next_lyric_idx = 0
        self.boxes = []
        self.next_side = "left"
        self.running = True

        # Minimize the empty root window and start the audio
        root.iconify()
        pygame.mixer.init()
        pygame.mixer.music.load(AUDIO_FILE)

        now = time.time()
        self.start_time = now
        self.last_frame_time = now

        pygame.mixer.music.play()
        self.tick()
        if ENABLE_FLIP:
            self.flip_all()

    def next_x_position(self):
        # Alternate horizontal position between left and right of center
        center_x = self.screen_w // 2
        offset = BOX_W + 60
        if self.next_side == "left":
            self.next_side = "right"
            return center_x - offset
        self.next_side = "left"
        return center_x + offset

    def flip_all(self):
        # Flip active cards back and forth between Set A (default) and Set B colors
        if not self.running:
            return
        for box in self.boxes:
            if box.flip_state:
                bg, fg = FLIP_A_BG, FLIP_A_FG
            else:
                bg, fg = FLIP_B_BG, FLIP_B_FG
            box.win.config(bg=bg)
            box.label.config(bg=bg, fg=fg)
            box.flip_state = not box.flip_state
        self.root.after(FLIP_MS, self.flip_all)

    def tick(self):
        # Calculate elapsed song time and frame delta time
        now = time.time()
        elapsed = now - self.start_time
        dt = now - self.last_frame_time
        self.last_frame_time = now

        # Spawn cards for lyrics whose timestamp has arrived
        while self.next_lyric_idx < len(LYRICS) and LYRICS[self.next_lyric_idx][0] <= elapsed:
            _, text = LYRICS[self.next_lyric_idx]
            x = self.next_x_position()
            y = (self.boxes[-1].y + BOX_H + GAP) if self.boxes else (self.screen_h - BOX_H)
            self.boxes.append(LyricCard(self.root, text, x, y))
            self.next_lyric_idx += 1

        # Move active cards up and remove ones that went offscreen
        dy = RISE_SPEED * dt
        remaining = []
        for box in self.boxes:
            box.rise(dy)
            if box.is_offscreen():
                box.destroy()
            else:
                remaining.append(box)
        self.boxes = remaining

        # Schedule the next frame while lyrics or cards remain
        if self.next_lyric_idx < len(LYRICS) or self.boxes:
            self.root.after(16, self.tick)
        else:
            self.running = False


if __name__ == "__main__":
    root = tk.Tk()
    LyricFloatApp(root)
    root.mainloop()
