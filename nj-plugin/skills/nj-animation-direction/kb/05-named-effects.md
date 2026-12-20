# Named effects: say the name, get the effect

An agent builds a fade unless the effect is named. These are names to direct with, not defaults:
pick at most one per page or film, and only when it explains the subject. House motion limits still
apply (`nj-ui-motion-laws`: a reduced-motion still for each, nothing that blocks reading or input).

Names 1-10: Charles Liu, "10 website effects AI won't add unless you name them",
https://www.facebook.com/share/r/1TWmRCVk9r/. "How" and "Cost" are our engineering notes, not his, and UNTESTED here.

| Name | What the viewer sees | How | Cost and fallback |
| --- | --- | --- | --- |
| Exploded view | scrolling splits an object into labelled parts, then joins them | parts as layers or a pre-rendered image sequence, scrubbed by scroll | weight of the sequence; still: the joined object with labels |
| Before/after hero | a divider dragged across two versions of one picture | two stacked images, `clip-path: inset()` from a range input | cheap; the range input makes it work by keyboard |
| Liquid distortion | a photo ripples and melts into the next section | WebGL displacement map between two textures | a GPU canvas; still: cross-fade |
| Venom button | the button grows tendrils toward the cursor | metaballs, or SVG blur plus a contrast filter | pointer only; touch gets the plain button |
| Spiral gallery | projects orbit the headline slowly | items placed on a spiral by angle, one rotation value | keep links focusable and the list order sane |
| Particle portrait | a photo becomes a moving 3D cloud of points | `THREE.Points`, position from pixels, depth from a depth map | 50-100k points at most; still: the photo |
| Image accordion | the hovered strip stretches, the others squeeze | flex row, `flex-grow` on hover and focus | animates layout: few items; stack on phones |
| ASCII animation | video redrawn as text characters | draw the frame small, map luminance to a character ramp | `aria-hidden`, one `<pre>` or a canvas |
| 3D parallax | a flat photo moves in depth with the cursor | photo plus depth map in a small shader | small amplitude; still: the photo |
| Dither explosion | a dotted image bursts into streaks of light | ordered dither to points, then move them along their radius | canvas or WebGL; never near flashing limits (3 per second) |
| Confetti burst | pieces fall and land on the button they came from | canvas particles with the button's top as a floor | rare successes only, one burst |
| Card stack hover | fanned cards spread, the front one lifts with a small overshoot | transform per card from its index | focus does the same as hover |
| Organic shimmer | soft colour drifts round the edge of a loading tile | blurred conic gradient behind a mask | loops: pause it off screen |

The last three are from "20 high craft transitions", https://www.facebook.com/share/r/18wsvEkd3f/;
the other 17 in that reel are recipes in `nj-ui-transitions`.

## Palette cycling: motion without moving a pixel

Mark Ferrari's technique, explained by Gregory Wieber, https://www.instagram.com/reel/DhHoRbLNhfI/.
The picture is stored once as palette indexes. Runs of neighbouring indexes are painted as gradients
along the path of the motion (a snowflake's fall, a ripple, a waterfall). Each tick rotates the colours
of a run, and the eye reads movement. One image replaces every frame.

- **Use it for** snow, rain, water, fire, smoke, neon, stars, a time-of-day change (cross-fade two palettes).
  Good for a wallpaper, a pixel-art game background, a loading scene.
- **Snow:** make one colour of the run white and the rest the background's colours. Only the white seems to fall.
- **Loop:** a run of `n` colours loops perfectly after `n` steps. Give runs different speeds.
- **Never** resize the indexed image with smoothing or save it as JPEG: both invent colours between indexes.
- **Reduced motion:** stop the rotation; the still picture is complete.

```js
// Colours of one tick. palette: [[r,g,b],...]; cycles: [{from, to, fps}], `to` included.
function cycledPalette(palette, cycles, seconds) {
  const out = palette.slice();
  for (const { from, to, fps } of cycles) {
    const n = to - from + 1, shift = Math.floor(seconds * fps) % n;
    for (let i = 0; i < n; i++) out[from + (i + shift) % n] = palette[from + i];
  }
  return out;
}
// indexes: Uint8Array, one palette index per pixel; image: an ImageData of the same size.
function paint(image, indexes, palette) {
  const px = image.data;
  for (let i = 0; i < indexes.length; i++) {
    const c = palette[indexes[i]];
    px[i * 4] = c[0]; px[i * 4 + 1] = c[1]; px[i * 4 + 2] = c[2]; px[i * 4 + 3] = 255;
  }
}
```

It is a pure function of time, so HyperFrames and Remotion can seek it. Draw small (320 x 180) and scale
the canvas with `image-rendering: pixelated`. On a big canvas, do the lookup in a shader instead.
