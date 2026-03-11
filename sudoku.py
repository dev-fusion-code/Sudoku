import tkinter as tk
from tkinter import messagebox

PUZZLES = [
    #dictionary of puzzles
    #1
    {
        "initial": [[5, 3, 0, 0, 7, 0, 0, 0, 0], [6, 0, 0, 1, 9, 5, 0, 0, 0], [0, 9, 8, 0, 0, 0, 0, 6, 0], [8, 0, 0, 0, 6, 0, 0, 0, 3], [4, 0, 0, 8, 0, 3, 0, 0, 1], [7, 0, 0, 0, 2, 0, 0, 0, 6], [0, 6, 0, 0, 0, 0, 2, 8, 0], [0, 0, 0, 4, 1, 9, 0, 0, 5], [0, 0, 0, 0, 8, 0, 0, 7, 9]], 
        "solved": [[5, 3, 4, 6, 7, 8, 9, 1, 2], [6, 7, 2, 1, 9, 5, 3, 4, 8], [1, 9, 8, 3, 4, 2, 5, 6, 7], [8, 5, 9, 7, 6, 1, 4, 2, 3], [4, 2, 6, 8, 5, 3, 7, 9, 1], [7, 1, 3, 9, 2, 4, 8, 5, 6], [9, 6, 1, 5, 3, 7, 2, 8, 4], [2, 8, 7, 4, 1, 9, 6, 3, 5], [3, 4, 5, 2, 8, 6, 1, 7, 9]]
    },
    #2
    {
        "initial": [[0, 2, 0, 0, 0, 0, 0, 9, 0], [0, 0, 0, 3, 2, 7, 1, 0, 0], [3, 0, 1, 6, 0, 0, 0, 5, 0], [5, 0, 0, 4, 0, 0, 0, 0, 1], [0, 7, 0, 0, 1, 0, 0, 8, 0], [6, 0, 0, 0, 0, 2, 0, 0, 5], [0, 8, 0, 0, 0, 5, 9, 0, 4], [0, 0, 4, 7, 9, 6, 0, 0, 0], [0, 3, 0, 0, 0, 0, 0, 6, 0]],
        "solved": [[8, 2, 7, 1, 5, 4, 3, 9, 6], [9, 6, 5, 3, 2, 7, 1, 4, 8], [3, 4, 1, 6, 8, 9, 7, 5, 2], [5, 9, 3, 4, 6, 8, 2, 7, 1], [4, 7, 2, 5, 1, 3, 6, 8, 9], [6, 1, 8, 9, 7, 2, 4, 3, 5], [7, 8, 6, 2, 3, 5, 9, 1, 4], [1, 5, 4, 7, 9, 6, 8, 2, 3], [2, 3, 9, 8, 4, 1, 5, 6, 7]]
    },
    #3
    {
        "initial": [[0, 0, 0, 2, 6, 0, 7, 0, 1], [6, 8, 0, 0, 7, 0, 0, 9, 0], [1, 9, 0, 0, 0, 4, 5, 0, 0], [8, 2, 0, 1, 0, 0, 0, 4, 0], [0, 0, 4, 6, 0, 2, 9, 0, 0], [0, 5, 0, 0, 0, 3, 0, 2, 8], [0, 0, 9, 3, 0, 0, 0, 7, 4], [0, 4, 0, 0, 5, 0, 0, 3, 6], [7, 0, 3, 0, 1, 8, 0, 0, 0]],
        "solved": [[4, 3, 5, 2, 6, 9, 7, 8, 1], [6, 8, 2, 5, 7, 1, 4, 9, 3], [1, 9, 7, 8, 3, 4, 5, 6, 2], [8, 2, 6, 1, 9, 5, 3, 4, 7], [3, 7, 4, 6, 8, 2, 9, 1, 5], [9, 5, 1, 7, 4, 3, 6, 2, 8], [5, 1, 9, 3, 2, 6, 8, 7, 4], [2, 4, 8, 9, 5, 7, 1, 3, 6], [7, 6, 3, 4, 1, 8, 2, 5, 9]]
    },
    #4
    {
        "initial": [[1, 0, 0, 4, 8, 9, 0, 0, 6], [7, 3, 0, 0, 0, 0, 0, 4, 0], [0, 0, 0, 0, 0, 1, 2, 9, 5], [0, 0, 7, 1, 2, 0, 6, 0, 0], [5, 0, 0, 7, 0, 3, 0, 0, 8], [0, 0, 6, 0, 9, 5, 7, 0, 0], [9, 1, 4, 6, 0, 0, 0, 0, 0], [0, 2, 0, 0, 0, 0, 0, 3, 7], [8, 0, 0, 5, 1, 2, 0, 0, 4]],
        "solved": [[1, 5, 2, 4, 8, 9, 3, 7, 6], [7, 3, 9, 2, 5, 6, 8, 4, 1], [4, 6, 8, 3, 7, 1, 2, 9, 5], [3, 8, 7, 1, 2, 4, 6, 5, 9], [5, 9, 1, 7, 6, 3, 4, 2, 8], [2, 4, 6, 8, 9, 5, 7, 1, 3], [9, 1, 4, 6, 3, 7, 5, 8, 2], [6, 2, 5, 9, 4, 8, 1, 3, 7], [8, 7, 3, 5, 1, 2, 9, 6, 4]]
    },
    #5
    {
        "initial": [[0, 0, 1, 6, 0, 2, 4, 0, 0], [7, 9, 0, 0, 4, 0, 0, 5, 1], [0, 6, 0, 5, 0, 0, 0, 8, 0], [0, 3, 0, 0, 5, 0, 0, 1, 0], [2, 0, 6, 0, 0, 0, 9, 0, 3], [0, 7, 0, 0, 2, 0, 0, 4, 0], [0, 4, 0, 0, 0, 9, 0, 6, 0], [9, 1, 0, 0, 6, 0, 0, 2, 4], [0, 0, 7, 4, 0, 5, 1, 0, 0]],
        "solved": [[5, 8, 1, 6, 7, 2, 4, 3, 9], [7, 9, 2, 8, 4, 3, 6, 5, 1], [3, 6, 4, 5, 9, 1, 7, 8, 2], [4, 3, 8, 9, 5, 7, 2, 1, 6], [2, 5, 6, 1, 8, 4, 9, 7, 3], [1, 7, 9, 3, 2, 6, 8, 4, 5], [8, 4, 5, 2, 1, 9, 3, 6, 7], [9, 1, 3, 7, 6, 8, 5, 2, 4], [6, 2, 7, 4, 3, 5, 1, 9, 8]]
    }
]

class SudokuGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")
        self.root.geometry("400x450")
        self.cells = {}
        self.current_puzzle_index = 0
        self.create_grid()
        self.create_buttons()
        self.load_board()

    def validate_input(self, P):
        if P == "" or (P.isdigit() and len(P) == 1 and P != "0"):
            return True
        return False

    def create_grid(self):
        vcmd = (self.root.register(self.validate_input), '%P')
        board_frame = tk.Frame(self.root, bg="black", bd=2)
        board_frame.pack(pady=20)
        
        for row in range(9):
            for col in range(9):
                pad_y = (3 if row % 3 == 0 else 1, 0)
                pad_x = (3 if col % 3 == 0 else 1, 0)
                if row == 8: pad_y = (pad_y[0], 3)
                if col == 8: pad_x = (pad_x[0], 3)
                
                entry = tk.Entry(
                    board_frame, width=2, font=('Arial', 18, 'bold'), 
                    justify="center", validate="key", validatecommand=vcmd
                )
                entry.grid(row=row, column=col, padx=pad_x, pady=pad_y, sticky="nsew")
                self.cells[(row, col)] = entry

    def create_buttons(self):
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        change_btn = tk.Button(button_frame, text="Change", font=('Arial', 12), command=self.change_puzzle, width=8)
        change_btn.grid(row=0, column=0, padx=10)

        reset_btn = tk.Button(button_frame, text="Reset", font=('Arial', 12), command=self.reset_board, width=8)
        reset_btn.grid(row=0, column=1, padx=10)
        
        submit_btn = tk.Button(button_frame, text="Submit", font=('Arial', 12), command=self.check_board, width=8)
        submit_btn.grid(row=0, column=2, padx=10)

    def load_board(self):
        initial_board = PUZZLES[self.current_puzzle_index]["initial"]
        for row in range(9):
            for col in range(9):
                value = initial_board[row][col]
                entry = self.cells[(row, col)]
                entry.config(state="normal")
                entry.delete(0, tk.END)
                if value != 0:
                    entry.insert(0, str(value))
                    entry.config(state="readonly", fg="blue", readonlybackground="lightgray")
                else:
                    entry.config(fg="black", bg="white")

    def change_puzzle(self):
        self.current_puzzle_index = (self.current_puzzle_index + 1) % len(PUZZLES)
        self.load_board()

    def reset_board(self):
        self.load_board()

    def check_board(self):
        solved_board = PUZZLES[self.current_puzzle_index]["solved"]
        for row in range(9):
            for col in range(9):
                entry_val = self.cells[(row, col)].get()
                correct_val = str(solved_board[row][col])
                if entry_val == "":
                    messagebox.showwarning("Incomplete", "There are many boxes left to be filled!")
                    return
                elif entry_val != correct_val:
                    messagebox.showerror("Incorrect", "There are errors in the puzzle. Keep trying!")
                    return
        messagebox.showinfo("Congratulations!", "You solved the Sudoku puzzle correctly!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGame(root)
    root.mainloop()