import tkinter as tk
from tkinter import font as tkfont
import engine

BG          = "#0d1117"
PANEL_BG    = "#161b22"
CELL_IDLE   = "#1c2230"
CELL_HOVER  = "#232d3f"
CELL_X      = "#1c2230"
CELL_O      = "#1c2230"
WIN_CELL    = "#162032"

ACCENT_X    = "#58a6ff"
ACCENT_O    = "#f97316"
ACCENT_DRAW = "#8b949e"
TEXT_MAIN   = "#e6edf3"
TEXT_SUB    = "#8b949e"
BTN_BG      = "#21262d"
BTN_HOVER   = "#30363d"

class TicTacToeGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Tic-Tac-Toe ✦ AI Edition")
        self.configure(bg=BG)
        self.resizable(True, True)
        self.minsize(440, 560)

        # Center Window
        win_w, win_h = 500, 680
        x = (self.winfo_screenwidth() - win_w) // 2
        y = (self.winfo_screenheight() - win_h) // 2
        self.geometry(f"{win_w}x{win_h}+{x}+{y}")

        # Core Game Logic Integration
        self.game = engine.TicTacToeLogic()

        self.difficulty = tk.StringVar(value="Hard")
        self.status_text = tk.StringVar(value="Your Turn (X)")
        self.score = {"X": 0, "Draw": 0, "O": 0}
        self.anim_after = None

        self._build_ui()
        self._update_board()

    def _build_ui(self):
        main_frame = tk.Frame(self, bg=BG)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Header
        fnt_title = tkfont.Font(family="Segoe UI", size=24, weight="bold")
        tk.Label(main_frame, text="✦ Tic-Tac-Toe ✦", font=fnt_title, bg=BG, fg=TEXT_MAIN).pack()

        # Controls
        ctrl = tk.Frame(main_frame, bg=PANEL_BG)
        ctrl.pack(fill="x", pady=15)
        
        diff_fmt = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        tk.Label(ctrl, text="Difficulty:", font=diff_fmt, bg=PANEL_BG, fg=TEXT_SUB).pack(side="left", padx=10)
        
        for lvl, col in [("Easy", "#3fb950"), ("Medium", "#d29922"), ("Hard", "#f85149")]:
            tk.Radiobutton(
                ctrl, text=lvl, variable=self.difficulty, value=lvl,
                font=diff_fmt, bg=PANEL_BG, fg=col, selectcolor=PANEL_BG,
                indicatoron=False, relief="flat", cursor="hand2", command=self.reset_game
            ).pack(side="left", padx=5, pady=5)

        # Scoreboard
        scores = tk.Frame(main_frame, bg=PANEL_BG)
        scores.pack(fill="x", pady=(0, 15), ipady=10)
        
        fnt_score = tkfont.Font(family="Segoe UI", size=18, weight="bold")
        for label, key, color in [("You (X)", "X", ACCENT_X), ("Draws", "Draw", ACCENT_DRAW), ("AI (O)", "O", ACCENT_O)]:
            col_frm = tk.Frame(scores, bg=PANEL_BG)
            col_frm.pack(side="left", expand=True)
            tk.Label(col_frm, text=label, bg=PANEL_BG, fg=TEXT_SUB).pack()
            lbl = tk.Label(col_frm, text="0", font=fnt_score, bg=PANEL_BG, fg=color)
            lbl.pack()
            setattr(self, f"score_lbl_{key}", lbl)

        # Status Banner
        fnt_status = tkfont.Font(family="Segoe UI", size=14, weight="bold")
        self.status = tk.Label(main_frame, textvariable=self.status_text, font=fnt_status, bg=PANEL_BG, fg=ACCENT_X, pady=8)
        self.status.pack(fill="x", pady=(0, 15))

        # Game Board (Resizeable)
        self.canvas_frame = tk.Frame(main_frame, bg=BG)
        self.canvas_frame.pack(fill="both", expand=True)
        
        self.canvas = tk.Canvas(self.canvas_frame, bg=BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        
        self.lines = [
            self.canvas.create_line(0,0,0,0, fill="#21262d", width=2),
            self.canvas.create_line(0,0,0,0, fill="#21262d", width=2),
            self.canvas.create_line(0,0,0,0, fill="#21262d", width=2),
            self.canvas.create_line(0,0,0,0, fill="#21262d", width=2)
        ]

        self.cells = []
        for i in range(9):
            rect = self.canvas.create_rectangle(0,0,0,0, fill=CELL_IDLE, outline="")
            txt = self.canvas.create_text(0,0, text="", font=tkfont.Font(family="Segoe UI", size=52, weight="bold"))
            self.cells.append({"rect": rect, "txt": txt, "font": tkfont.Font(family="Segoe UI", size=52, weight="bold")})
            
            for tag in (rect, txt):
                self.canvas.tag_bind(tag, "<Enter>", lambda e, idx=i: self._hover(idx, True))
                self.canvas.tag_bind(tag, "<Leave>", lambda e, idx=i: self._hover(idx, False))
                self.canvas.tag_bind(tag, "<Button-1>", lambda e, idx=i: self.on_click(idx))

        # Bind the resize event to re-draw the canvas elements
        self.canvas.bind("<Configure>", self._on_resize)

        # Bottom Buttons
        btns = tk.Frame(main_frame, bg=BG)
        btns.pack(fill="x", pady=(15, 0))
        
        fnt_btn = tkfont.Font(family="Segoe UI", size=11, weight="bold")
        for text, cmd in [("⟳ Restart", self.reset_game), ("✕ Quit", self.destroy)]:
            btn = tk.Label(btns, text=text, font=fnt_btn, bg=BTN_BG, fg=TEXT_MAIN, pady=10, cursor="hand2")
            btn.pack(side="left", expand=True, padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=BTN_HOVER))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=BTN_BG))
            btn.bind("<Button-1>", lambda e, c=cmd: c())

    def _on_resize(self, event):
        # Ensure the board remains perfectly square based on the smaller dimension available
        size = min(event.width, event.height)
        if size < 50: return # ignore extremely small draws
        
        # Center the square within the available rectangular canvas space
        pad_x = (event.width - size) / 2
        pad_y = (event.height - size) / 2
        
        cell_size = size / 3
        
        # Adjust grid lines
        self.canvas.coords(self.lines[0], pad_x + cell_size,     pad_y,                 pad_x + cell_size,     pad_y + size)
        self.canvas.coords(self.lines[1], pad_x + cell_size * 2, pad_y,                 pad_x + cell_size * 2, pad_y + size)
        self.canvas.coords(self.lines[2], pad_x,                 pad_y + cell_size,     pad_x + size,          pad_y + cell_size)
        self.canvas.coords(self.lines[3], pad_x,                 pad_y + cell_size * 2, pad_x + size,          pad_y + cell_size * 2)

        # Scale font dynamically (about 40% of cell size)
        new_font_size = max(10, int(cell_size * 0.4))

        # Adjust cells and text geometry
        for i in range(9):
            row, col = divmod(i, 3)
            x1 = pad_x + col * cell_size + 4
            y1 = pad_y + row * cell_size + 4
            x2 = x1 + cell_size - 8
            y2 = y1 + cell_size - 8
            
            self.canvas.coords(self.cells[i]["rect"], x1, y1, x2, y2)
            self.canvas.coords(self.cells[i]["txt"], (x1+x2)/2, (y1+y2)/2)
            
            # Update the underlying font object
            self.cells[i]["font"].configure(size=new_font_size)
            self.canvas.itemconfig(self.cells[i]["txt"], font=self.cells[i]["font"])

    def _hover(self, idx, entering):
        if self.game.game_over or self.game.board[idx] != 0: 
            return
        color = CELL_HOVER if entering else CELL_IDLE
        self.canvas.itemconfig(self.cells[idx]["rect"], fill=color)
        self.canvas.config(cursor="hand2" if entering else "")

    def on_click(self, idx):
        if self.game.game_over or self.game.board[idx] != 0:
            return
            
        self.game.make_move(idx, 1) # Human is 1
        self._update_board()
        self.process_turn_end(player=1)
        
        if not self.game.game_over:
            self.canvas.config(cursor="watch")
            self.update_idletasks()
            self.after(50, self.ai_turn)

    def ai_turn(self):
        move = self.game.get_ai_move(self.difficulty.get())
        if move is not None:
            self.game.make_move(move, 2) # AI is 2
        self._update_board()
        self.process_turn_end(player=2)
        if not self.game.game_over:
            self.canvas.config(cursor="")

    def process_turn_end(self, player):
        winner, win_line = self.game.check_winner()
        
        if self.game.game_over:
            self.canvas.config(cursor="")
            if winner == 1:
                self.score["X"] += 1
                self._end_alert("🎉 You Win!", ACCENT_X, win_line)
            elif winner == 2:
                self.score["O"] += 1
                self._end_alert("🤖 AI Wins!", ACCENT_O, win_line)
            else:
                self.score["Draw"] += 1
                self._end_alert("🤝 It's a draw!", ACCENT_DRAW, [])
                
            self.score_lbl_X.config(text=str(self.score["X"]))
            self.score_lbl_O.config(text=str(self.score["O"]))
            self.score_lbl_Draw.config(text=str(self.score["Draw"]))
        else:
            turn_txt = "AI Turn (O)" if player == 1 else "Your Turn (X)"
            turn_col = ACCENT_O if player == 1 else ACCENT_X
            self.status_text.set(turn_txt)
            self.status.config(fg=turn_col)

    def _end_alert(self, text, color, win_line):
        self.status_text.set(text)
        self.status.config(fg=color)
        
        if win_line:
            toggle = [True]
            def pulse():
                if not self.game.game_over: return
                fill = color if toggle[0] else WIN_CELL
                for idx in win_line:
                    self.canvas.itemconfig(self.cells[idx]["rect"], fill=fill)
                toggle[0] = not toggle[0]
                self.anim_after = self.after(500, pulse)
            pulse()

    def _update_board(self):
        for idx, val in enumerate(self.game.board):
            cell = self.cells[idx]
            if val == 1:
                self.canvas.itemconfig(cell["txt"], text="X", fill=ACCENT_X)
                self.canvas.itemconfig(cell["rect"], fill=CELL_X)
            elif val == 2:
                self.canvas.itemconfig(cell["txt"], text="O", fill=ACCENT_O)
                self.canvas.itemconfig(cell["rect"], fill=CELL_O)
            else:
                self.canvas.itemconfig(cell["txt"], text="", fill=TEXT_MAIN)
                self.canvas.itemconfig(cell["rect"], fill=CELL_IDLE)

    def reset_game(self):
        if self.anim_after:
            self.after_cancel(self.anim_after)
            self.anim_after = None
            
        self.game.reset()
        self.status_text.set("Your Turn (X)")
        self.status.config(fg=ACCENT_X)
        self.canvas.config(cursor="")
        self._update_board()

if __name__ == "__main__":
    app = TicTacToeGUI()
    app.mainloop()
