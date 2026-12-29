from main import Window, Maze
w=Window(800,600)
try:
    m=Maze(20,20,7,9,30,30,w,seed=42,animation_delay=0.0005)
    assert m.solve()
    assert m.solution_path[0] == (0,0) and m.solution_path[-1] == (8,6)
    items=m._move_items
    colors=[w._canvas.itemcget(i,"fill") for i in items]
    assert "gray" in colors and "red" in colors
    topmost={}
    for item in items:
        x1,y1,x2,y2=w._canvas.coords(item)
        key=tuple(sorted(((x1,y1),(x2,y2))))
        topmost[key]=w._canvas.itemcget(item,"fill")
    red=sum(c=="red" for c in topmost.values())
    gray=sum(c=="gray" for c in topmost.values())
    assert red==len(m.solution_path)-1 and gray>0
    print(f"Native visual recursive solve: {red} final red edges, {gray} gray backtracks PASS")
    old=set(items)
    assert m.solve()
    assert not old.intersection(w._canvas.find_all())
    print("Native repeat solve old paths cleaned PASS")
finally:
    w._root.destroy()
