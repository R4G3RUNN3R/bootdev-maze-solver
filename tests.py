import unittest
from main import Maze, Cell

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        rows, cols = 10, 12
        m = Maze(0, 0, rows, cols, 10, 10)
        self.assertEqual(len(m._Maze__cells), cols)
        self.assertEqual(len(m._Maze__cells[0]), rows)

    def test_nonsquare_wide(self):
        m = Maze(3, 7, 2, 15, 8, 11)
        self.assertEqual(len(m._Maze__cells), 15)
        self.assertTrue(all(len(col) == 2 for col in m._Maze__cells))
        self.assertEqual(len({id(c) for col in m._Maze__cells for c in col}), 30)

    def test_single_cell(self):
        m = Maze(0, 0, 1, 1, 10, 10)
        self.assertIsInstance(m._Maze__cells[0][0], Cell)

    def test_entrance_exit(self):
        m=Maze(0,0,3,5,10,10,seed=7)
        cells=m._Maze__cells
        self.assertFalse(cells[0][0].has_top_wall)
        self.assertFalse(cells[-1][-1].has_bottom_wall)
        self.assertTrue(all(cells[i][0].has_top_wall for i in range(1,5)))
        self.assertTrue(all(cells[i][-1].has_bottom_wall for i in range(4)))

    def test_perfect_maze(self):
        for rows,cols in [(1,1),(3,5),(20,30)]:
            with self.subTest(rows=rows, cols=cols):
                m=Maze(0,0,rows,cols,10,10,seed=42)
                c=m._Maze__cells
                self.assertTrue(all(not x.visited for col in c for x in col))
                edges=0
                for i in range(cols):
                    for j in range(rows):
                        if i+1 < cols:
                            self.assertEqual(c[i][j].has_right_wall,c[i+1][j].has_left_wall)
                            edges+=not c[i][j].has_right_wall
                        if j+1 < rows:
                            self.assertEqual(c[i][j].has_bottom_wall,c[i][j+1].has_top_wall)
                            edges+=not c[i][j].has_bottom_wall
                self.assertEqual(edges, rows*cols-1)
                reached={(0,0)}
                queue=[(0,0)]
                while queue:
                    i,j=queue.pop()
                    for di,dj,wall in ((-1,0,"left"),(1,0,"right"),(0,-1,"top"),(0,1,"bottom")):
                        ni,nj=i+di,j+dj
                        if 0<=ni<cols and 0<=nj<rows and (ni,nj) not in reached and not getattr(c[i][j],"has_"+wall+"_wall"):
                            reached.add((ni,nj));queue.append((ni,nj))
                self.assertEqual(len(reached),rows*cols)

    def test_seed_reproducibility(self):
        def signature(m):
            return tuple(tuple(tuple(getattr(cell,"has_"+w+"_wall") for w in ("left","right","top","bottom")) for cell in col) for col in m._Maze__cells)
        self.assertEqual(signature(Maze(0,0,8,8,10,10,seed=11)),signature(Maze(0,0,8,8,10,10,seed=11)))
        self.assertNotEqual(signature(Maze(0,0,8,8,10,10,seed=11)),signature(Maze(0,0,8,8,10,10,seed=12)))

    def test_reset_visited(self):
        m=Maze(0,0,3,4,10,10,seed=1)
        self.assertTrue(all(not c.visited for col in m._Maze__cells for c in col))
        for col in m._Maze__cells:
            for c in col:
                c.visited=True
        m._Maze__reset_cells_visited()
        self.assertTrue(all(not c.visited for col in m._Maze__cells for c in col))

    def test_solver_path(self):
        for rows,cols,seed in [(1,1,1),(5,7,42),(15,19,5),(20,30,7)]:
            with self.subTest(rows=rows,cols=cols,seed=seed):
                m=Maze(0,0,rows,cols,10,10,seed=seed)
                self.assertTrue(m.solve())
                path=m.solution_path
                self.assertEqual(path[0],(0,0))
                self.assertEqual(path[-1],(cols-1,rows-1))
                self.assertEqual(len(set(path)),len(path))
                for (i,j),(ni,nj) in zip(path,path[1:]):
                    wall={(1,0):"right",(-1,0):"left",(0,1):"bottom",(0,-1):"top"}[(ni-i,nj-j)]
                    self.assertFalse(getattr(m._Maze__cells[i][j],"has_"+wall+"_wall"))
                old=path.copy()
                self.assertTrue(m.solve())
                self.assertEqual(m.solution_path,old)

    def test_solver_unsolvable(self):
        m=Maze(0,0,2,2,10,10,seed=1)
        c=m._Maze__cells
        c[0][0].has_right_wall=c[1][0].has_left_wall=True
        c[0][0].has_bottom_wall=c[0][1].has_top_wall=True
        self.assertFalse(m.solve())
        self.assertEqual(m.solution_path,[])

if __name__ == "__main__":
    unittest.main()
