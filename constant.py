# =========================================================================
#          Modern & Clean Tic-Tac-Toe Color Scheme
# =========================================================================

WIDTH  = 600
HEIGHT = 600

ROWS = 3
COLS = 3
SQSIZE = WIDTH // ROWS

# ───────────────────────────────────────────────
#          Background & Board
# ───────────────────────────────────────────────
BG_COLOR    = (30,  35,  40)     # dark charcoal - modern & elegant
LINE_COLOR  = (60,  65,  75)     # softer gray for grid lines (less harsh)

# ───────────────────────────────────────────────
#          Players (O and X)
# ───────────────────────────────────────────────
CIRC_COLOR  = (240, 240, 245)    # almost white / very light cool gray – clean
CROSS_COLOR = (220,  60,  60)    # strong red-coral – energetic & visible

# Alternative cross color options (pick one):
# CROSS_COLOR = (100, 180, 255)  # cool blue
# CROSS_COLOR = (255, 215, 0)    # gold / yellow (luxury feel)
# CROSS_COLOR = (100, 220, 100)  # fresh lime green

# ───────────────────────────────────────────────
#          Winning line (add this later if you want)
# ───────────────────────────────────────────────
WIN_LINE_COLOR = (255, 215, 0)   # gold – looks celebratory

# ───────────────────────────────────────────────
#          Drawing settings (same as yours, just grouped)
# ───────────────────────────────────────────────
RADIUS      = SQSIZE // 4
LINE_WIDTH  = 15
CIRC_WIDTH  = 15
CROSS_WIDTH = 20
OFFSET      = 50