from tkinter import Tk, BOTH, Canvas
import time
import random
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass(frozen=True)
class Line:
    p1: Point
    p2: Point

    def draw(self, canvas, fill_color):
        return canvas.create_line(self.p1.x, self.p1.y, self.p2.x, self.p2.y,
                                  fill=fill_color, width=2)

class Window:
    def __init__(self, width, height):
        self._root = Tk()
        self._root.title("Maze Solver")
        self._canvas = Canvas(self._root, width=width, height=height, bg="white")
        self._canvas.pack(fill=BOTH, expand=True)
        self._running = False
        self._root.protocol("WM_DELETE_WINDOW", self.close)

    def draw_line(self, line, fill_color="black"):
        return line.draw(self._canvas, fill_color)

    def redraw(self):
        self._root.update_idletasks()
        self._root.update()

    def wait_for_close(self):
        self._running = True
        try:
            while self._running:
                self.redraw()
                time.sleep(0.01)
        finally:
            self._root.destroy()

    def close(self):
        self._running = False

class Cell:
    def __init__(self, win=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = self.__y1 = self.__x2 = self.__y2 = -1.0
        self.visited = False
        self.__win = win
        self._wall_items = []

    def draw(self, x1, y1, x2, y2):
        self.__x1, self.__y1, self.__x2, self.__y2 = x1, y1, x2, y2
        if self.__win is None:
            return
        for item in self._wall_items:
            self.__win._canvas.delete(item)
        self._wall_items.clear()
        nw, ne, sw, se = Point(x1, y1), Point(x2, y1), Point(x1, y2), Point(x2, y2)
        for exists, a, b in (
            (self.has_left_wall, nw, sw),
            (self.has_right_wall, ne, se),
            (self.has_top_wall, nw, ne),
            (self.has_bottom_wall, sw, se),
        ):
            color = "black" if exists else "white"
            self._wall_items.append(self.__win.draw_line(Line(a, b), color))

    def draw_move(self, to_cell, undo=False):
        if self.__win is not None:
            def center(cell):
                return Point((cell.__x1 + cell.__x2) / 2,
                             (cell.__y1 + cell.__y2) / 2)
            return self.__win.draw_line(Line(center(self), center(to_cell)),
                                        "gray" if undo else "red")

class Maze:
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y,
                 win=None, seed=None, animation_delay=0.01):
        if min(num_rows, num_cols) < 1 or min(cell_size_x, cell_size_y) <= 0:
            raise ValueError("Maze dimensions must be positive")
        self.__x1, self.__y1 = x1, y1
        self.__num_rows, self.__num_cols = num_rows, num_cols
        self.__cell_size_x, self.__cell_size_y = cell_size_x, cell_size_y
        self.__win, self.__delay = win, animation_delay
        self.__cells = []
        self.__rng = random.Random()
        if seed is not None:
            self.__rng.seed(seed)
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()
        self._move_items = []
        self.solution_path = []

    def __create_cells(self):
        self.__cells = [[Cell(self.__win) for _ in range(self.__num_rows)]
                        for _ in range(self.__num_cols)]
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        x = self.__x1 + i * self.__cell_size_x
        y = self.__y1 + j * self.__cell_size_y
        self.__cells[i][j].draw(x, y, x + self.__cell_size_x, y + self.__cell_size_y)
        self.__animate()

    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__cells[-1][-1].has_bottom_wall = False
        self.__draw_cell(0, 0)
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __break_walls_r(self, i, j):
        cell = self.__cells[i][j]
        cell.visited = True
        while True:
            candidates = []
            for di, dj, wall, opposite in (
                (-1,0,"left","right"), (1,0,"right","left"),
                (0,-1,"top","bottom"), (0,1,"bottom","top")
            ):
                ni, nj = i + di, j + dj
                if (0 <= ni < self.__num_cols and 0 <= nj < self.__num_rows
                    and not self.__cells[ni][nj].visited):
                    candidates.append((ni,nj,wall,opposite))
            if not candidates:
                self.__draw_cell(i,j)
                return
            ni,nj,wall,opposite = self.__rng.choice(candidates)
            other = self.__cells[ni][nj]
            setattr(cell, "has_" + wall + "_wall", False)
            setattr(other, "has_" + opposite + "_wall", False)
            self.__draw_cell(i, j)
            self.__draw_cell(ni, nj)
            self.__break_walls_r(ni, nj)

    def __reset_cells_visited(self):
        for col in self.__cells:
            for cell in col:
                cell.visited = False

    def solve(self):
        self.__reset_cells_visited()
        if self.__win is not None:
            for item in self._move_items:
                self.__win._canvas.delete(item)
        self._move_items.clear()
        self.solution_path.clear()
        return self.__solve_r(0, 0)

    def __solve_r(self, i, j):
        self.__animate()
        cell = self.__cells[i][j]
        cell.visited = True
        self.solution_path.append((i,j))
        if (i,j) == (self.__num_cols-1,self.__num_rows-1):
            return True
        for di,dj,wall,opposite in (
            (-1,0,"left","right"),(1,0,"right","left"),
            (0,-1,"top","bottom"),(0,1,"bottom","top")
        ):
            ni,nj = i+di,j+dj
            if not (0 <= ni < self.__num_cols and 0 <= nj < self.__num_rows):
                continue
            other = self.__cells[ni][nj]
            if (other.visited or getattr(cell,"has_"+wall+"_wall")
                or getattr(other,"has_"+opposite+"_wall")):
                continue
            item = cell.draw_move(other)
            if item is not None:
                self._move_items.append(item)
            if self.__solve_r(ni,nj):
                return True
            item = cell.draw_move(other, undo=True)
            if item is not None:
                self._move_items.append(item)
        self.solution_path.pop()
        return False

    def __animate(self):
        if self.__win is not None:
            self.__win.redraw()
            if self.__delay > 0:
                time.sleep(self.__delay)

def main():
    win = Window(800, 600)
    maze = Maze(20, 20, 12, 16, 40, 40, win)
    maze.solve()
    win.wait_for_close()

if __name__ == "__main__":
    main()
