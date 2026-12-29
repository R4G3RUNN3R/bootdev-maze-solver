from main import Window, Maze
w=Window(800,600)
try:
    m=Maze(20,20,5,7,30,30,w,seed=42,animation_delay=0)
    cells=m._Maze__cells
    start=cells[0][0]; end=cells[-1][-1]
    assert w._canvas.itemcget(start._wall_items[2], "fill") == "white"
    assert w._canvas.itemcget(end._wall_items[3], "fill") == "white"
    interior_white=sum(w._canvas.itemcget(k,"fill")=="white" for col in cells for c in col for k in c._wall_items)
    assert interior_white == 2*(5*7-1)+2
    w.redraw()
    print("CH3 L3: native entrance and exit visually white PASS")
    print("CH3 L4: native recursive maze 5x7 rendered, 34 passages and 2 boundary openings PASS")
finally:
    w._root.destroy()
