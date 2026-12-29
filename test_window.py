from main import Window
w = Window(800, 600)
w.redraw()
assert w._root.winfo_ismapped()
assert int(w._canvas.cget("width")) == 800
assert int(w._canvas.cget("height")) == 600
assert not w._running
calls = []
def close():
    calls.append(w._running)
    w.close()
w._root.after(50, close)
w.wait_for_close()
assert calls == [True]
assert not w._running
print("Window displayed 800x600; native event loop responded to close and exited")
