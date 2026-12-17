#!/bin/zsh
# Copy week assets from the planning folders into the site (images resized to web JPEGs, student worksheets, interactives).
# Answer keys are never copied: they stay in Canvas.
set -e
cd "${0:A:h}/.."
W1="../In-Class Activities/Week 1 - Views and Sections"
mkdir -p assets/img assets/worksheets interactives
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W1/previews/render_blocks.png" --out assets/img/blocks.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W1/previews/render_flange.png" --out assets/img/flange_open.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W1/previews/render_flange_closed.png" --out assets/img/flange_closed.jpg >/dev/null
cp "$W1/worksheets/W1-Views-Classwork.pdf" "$W1/worksheets/W1-Sections-Classwork.pdf" assets/worksheets/
cp "$W1/web/week1_projection_trainer.html" "$W1/web/week1_section_explorer.html" interactives/
echo "assets copied"
