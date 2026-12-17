# ES 51 Companion

Companion site for **ES 51: Computer-Aided Machine Design** (Spring 2027): hands-on demos, interactive activities and a curated library of further resources, organised lecture by lecture.

Live site: https://seymurhh.github.io/es51-companion/

Assignments, slides, grades and announcements are on Canvas; this site holds open material only.

## Contents
- `index.html`, `schedule.html`, `weeks/week-NN.html`: the course by module, week and lecture.
- `interactives/`: stand-alone browser activities (three.js bundled, work offline).
- `library.html`: further resources, tagged by lecture and filterable by module.
- `assets/`: styles, images and student worksheets.

## Updating
1. Edit `tools/site_data.py` (lectures, demos, library).
2. `tools/copy_assets.sh` copies new demo assets from the planning folders.
3. `python3 tools/build_site.py` rebuilds every page.

Third-party: three.js (MIT licence), bundled inside the interactive pages.
