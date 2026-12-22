# The layout: rows, channels, lanes and labels

2. Cut the chain into **grid rows**, balanced (25 over 4 is 7+6+6+6, never
   7+7+7+4), every row running left → right; the wrap is an explicit arrow, not
   a lettered ring.
3. Columns are **shared by every grid row**, so the gaps between them are clear
   vertical strips from the top of the drawing to the bottom.
4. Terminators hang in a **band below** the chain; the applicant's rework task
   and the endings it reaches sit in a **band above** it, each at the column its
   own traffic averages out at.
5. Between the bands and the line lie **channels** — horizontal corridors that
   contain no shapes at all.
6. Every horizontal run of every connector takes a **lane in a channel**; every
   vertical run takes a **lane in a gutter**. A lane is granted only when
   nothing on it already holds that extent.
7. So a connector is: port → stub → channel lane → gutter lane → channel lane →
   stub → port; adjacent stages on one grid row skip all of it and run straight.
8. Geometry and routing settle **together** — the corridors decide how wide the
   gutters are, which decides where the shapes stand, which decides the
   corridors. Take the largest count seen; it converges in three passes.
9. Two stubs can still land in one column, because a stub is anchored to its
   shape and has no lane to choose. So the router **measures its own output**
   for runs within 6 px of each other and pushes a port aside until there are
   none.
10. Labels last, against the finished drawing: the midpoints of the edge's own
    segments, longest first, offset to either side; the first rectangle that
    clears every shape, every caption and every **other** connector wins. A
    caption may stand on its own line, with a knockout, and on nothing else.
