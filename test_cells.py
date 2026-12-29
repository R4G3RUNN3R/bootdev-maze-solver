from main import Window, Point, Line, Cell
w = Window(800, 600)
try:
    line = w.draw_line(Line(Point(12, 13), Point(55, 86)), "red")
    w.redraw()
    assert w._canvas.coords(line) == [12, 13, 55, 86]
    assert w._canvas.itemcget(line, "fill") == "red"
    assert float(w._canvas.itemcget(line, "width")) == 2
    print("CH2 L1: actual canvas line endpoints, color and width PASS")
    a, b = Cell(w), Cell(w)
    assert all(getattr(a, "has_"+k+"_wall") for k in ["left","right","top","bottom"])
    a.draw(10, 10, 50, 50)
    assert len(a._wall_items) == 4
    a.has_right_wall = False
    a.draw(10, 10, 50, 50)
    assert len(a._wall_items) == 4
    assert sum(w._canvas.itemcget(i,"fill")=="black" for i in a._wall_items)==3
    assert [50,10,50,50] in [w._canvas.coords(i) for i in a._wall_items if w._canvas.itemcget(i,"fill")=="white"]
    b.has_left_wall = False
    b.has_top_wall = False
    b.draw(50, 10, 90, 50)
    assert sum(w._canvas.itemcget(i,"fill")=="black" for i in b._wall_items)==2
    print("CH2 L2: actual cell walls four, three, two and removed wall coordinate PASS")
    f = a.draw_move(b)
    u = b.draw_move(a, undo=True)
    w.redraw()
    assert w._canvas.coords(f) == [30, 30, 70, 30]
    assert w._canvas.itemcget(f, "fill") == "red"
    assert w._canvas.coords(u) == [70, 30, 30, 30]
    assert w._canvas.itemcget(u, "fill") == "gray"
    print("CH2 L3: actual red forward and gray backtrack center coordinates PASS")
finally:
    w._root.destroy()
