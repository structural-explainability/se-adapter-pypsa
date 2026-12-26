# Battery Sketch

A working sketch to review: "Is the battery worth it?"
It is not part of the package or the published site.
Open `is-the-battery-worth-it.html` in a browser to try it.

The example is made up: four hours of synthetic demand, one coal plant,
one gas plant and one battery. It describes no real plant or plan.

- `is-the-battery-worth-it.source.html`: the page.
- `is-the-battery-worth-it.js` and `common.js`: its behavior.
- `sketch.css`: its styles.
- `savings.json`: what the battery saves at each gas price, before its cost, computed with PyPSA.

After a change, build the page again:

```shell
uv run python sketches/battery/build_sketch.py
```

Add `--solve` to compute `savings.json` again with PyPSA first.
