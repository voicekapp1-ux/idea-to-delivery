# Diagram style guide

One palette for every diagram, whatever the tool. A team with its own brand colours keeps them in the profile's `brand_colours`, and those win; keep the same meanings. New colours are offered to the profile with the user's yes.

## Colours (fill / stroke)

| Meaning | Fill | Stroke | Shape |
|---|---|---|---|
| Role A (the initiating party) | `#cfe1fd` | `#1558bc` | process |
| Role B (the other party) | `#dcfff1` | `#216e4e` | process |
| System step | `#f0f1f2` | `#7d818a` | process |
| Decision | `#fce4a6` | `#7f5f01` | decision |
| Good end (completed, signed, paid) | `#baf3db` | `#216e4e` | start-end |
| Exception / stop | `#ffd5d2` | `#ae2e24` | start-end, or process for an exception step |
| Note (a rule and its source) | `#fff5db` | none | sticky |

- Shape stroke width 0.5. Connectors `#758195`, width 2, angled, arrow at the end; decision exits labelled in bold ("Yes", "No", or the option).
- Text `#172b4d`, about 15.5px, centred in shapes. Title bold and larger.
- Map the roles in the profile onto these rows, and add a row with a new colour only after asking.

## Shapes and sizes

- Process 220 × 160. Decision about 260 × 190 (bigger for long questions). Start-end 220 × 160. Sticky 240 × 144.
- Text in a step: `Actor: action` ("Customer: Signs the document"). Short; details go to a note.

## Layout

- Left to right, one row of up to 6 steps, 125 between shapes (345 from one shape's left edge to the next).
- Continue on a new row about 540 below; the connector drops from the last shape and runs to the first shape of the next row.
- A decision's alternative path goes down from the decision into the space between rows.
- Notes in a row under the flow, 300 apart.

## Text blocks

1. Title (top left, bold): `<Family or Scenario n> · <Name>`.
2. One-line description under the title.
3. Version line where the diagram is versioned: "v3.3, 22 Nov 2026" (also in the title when versions coexist).
4. Key (bold, under the flow): "Key: blue = <role A> · green = <role B> · grey = system · yellow = decision · red = exception".
