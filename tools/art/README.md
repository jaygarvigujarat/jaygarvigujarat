# Pictures for news stories

Original computer-rendered pictures (Blender Cycles). Every story without a fitting real photo gets its own new picture.

1. `pip install -q bpy --break-system-packages` (about 430 MB, needs Python 3.13).
2. Copy `jgg3d.py` and `examples.py` to a work folder. Write `today.py`: `from jgg3d import *`, one `@scene` function for each story, last line `if __name__=="__main__": main()`. Parts of the examples can be reused with `from examples import road, phone, ball, garland`.
3. Quick look: `SPP=16 W=480 python3 today.py out`. Open every picture and fix it. Final: `SPP=24 W=960 python3 today.py final` (about 30 seconds each).
4. Save each picture as `art/<story id>.jpg` (960×540, JPEG quality 84) and give the story `"art":"<story id>"` in news.json.

Function `foo_bar` makes `foo-bar.jpg`. A scene may return an exposure number (0.5 = brighter, −0.5 = darker).

Helpers in `jgg3d.py`: `M` material, `box cyl rod sph tor lathe prism mesh` shapes, `land sea flat` ground and water, `blades tree pine leafball rock` nature, `sky plain lamp bulb` light, `desk paper coin diya text` objects, `cam(position, target, lens, f-stop)`.

What works well: one clear subject, close camera, real light (low sun or a soft lamp), 3 to 8 objects, strong colours. Everyday objects, landscapes, buildings, roads, tools and food look realistic. People and faces do not: leave them out.
Clear glass: use `alpha=.2`, not `trans=1`.

Rules: no real people, logos, brands or party symbols; no blood, victims, wreckage or weapons; for deaths use a quiet symbolic object or an empty place. The picture must not look like a photo of the event itself; the site labels it as a symbolic, computer-made picture.
