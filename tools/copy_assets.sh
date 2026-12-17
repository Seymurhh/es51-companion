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
W2="../In-Class Activities/Week 2 - Tolerances and DFM"
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W2/previews/render_tolerance_kit.png" --out assets/img/tolerance_kit.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W2/previews/render_dfm_kit.png" --out assets/img/dfm_kit.jpg >/dev/null
cp "$W2/worksheets/W2-Tolerances-Classwork.pdf" "$W2/worksheets/W2-DFM-Classwork.pdf" assets/worksheets/
cp "$W2/web/week2_tolerance_lab.html" "$W2/web/week2_laser_print_rules.html" interactives/
W3="../In-Class Activities/Week 3 - Machining and Statics"
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W3/previews/render_machining_kit.png" --out assets/img/machining_kit.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W3/previews/render_tipping.png" --out assets/img/tipping.jpg >/dev/null
cp "$W3/worksheets/W3-Machining-Classwork.pdf" "$W3/worksheets/W3-Tipping-Classwork.pdf" assets/worksheets/
cp "$W3/web/week3_machining.html" "$W3/web/week3_tipping.html" interactives/
W4="../In-Class Activities/Week 4 - Stiffness and Joining"
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W4/previews/render_beams.png" --out assets/img/beams.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W4/previews/render_frame.png" --out assets/img/frame.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W4/previews/render_locating.png" --out assets/img/locating.jpg >/dev/null
cp "$W4/worksheets/W4-Stiffness-Classwork.pdf" "$W4/worksheets/W4-Locating-Classwork.pdf" assets/worksheets/
cp "$W4/web/week4_beams.html" "$W4/web/week4_frame.html" "$W4/web/week4_locating.html" interactives/
W5="../In-Class Activities/Week 5 - Motors and Gearing"
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W5/previews/render_motor_lift.png" --out assets/img/motor_lift.jpg >/dev/null
sips -s format jpeg -s formatOptions 82 -Z 1400 "$W5/previews/render_gear_balance.png" --out assets/img/gear_balance.jpg >/dev/null
cp "$W5/worksheets/W5-Motor-Classwork.pdf" "$W5/worksheets/W5-Gearing-Classwork.pdf" assets/worksheets/
cp "$W5/web/week5_motor.html" "$W5/web/week5_gearing.html" interactives/
W6="../In-Class Activities/Week 6 - Moulding and Drivetrain"
for n in moulding drivetrain layout; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W6/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W6/worksheets/W6-Moulding-Classwork.pdf" "$W6/worksheets/W6-Drivetrain-Classwork.pdf" "$W6/worksheets/W6-Layout-Classwork.pdf" assets/worksheets/
cp "$W6/web/week6_moulding.html" "$W6/web/week6_drivetrain.html" "$W6/web/week6_layout.html" interactives/
W7="../In-Class Activities/Week 7 - Gear Forces and Bearings"
for n in gear_forces bearings; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W7/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W7/worksheets/W7-GearForces-Classwork.pdf" "$W7/worksheets/W7-Bearings-Classwork.pdf" assets/worksheets/
cp "$W7/web/week7_gear_forces.html" "$W7/web/week7_bearings.html" interactives/
W8="../In-Class Activities/Week 8 - Stress, Stack-ups and GD&T"
for n in coupons gdt; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W8/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W8/worksheets/W8-Stress-Classwork.pdf" "$W8/worksheets/W8-Stackup-Classwork.pdf" "$W8/worksheets/W8-GDT-Classwork.pdf" assets/worksheets/
cp "$W8/web/week8_stress.html" "$W8/web/week8_stackup.html" "$W8/web/week8_gdt.html" interactives/
W9="../In-Class Activities/Week 9 - Compliance and Testing"
for n in flexure brackets; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W9/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W9/worksheets/W9-Flexure-Classwork.pdf" "$W9/worksheets/W9-Testing-Classwork.pdf" assets/worksheets/
cp "$W9/web/week9_flexure.html" "$W9/web/week9_brackets.html" interactives/
W10="../In-Class Activities/Week 10 - Mechanisms"
for n in fourbar servo toggle; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W10/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W10/worksheets/W10-Linkages-Classwork.pdf" "$W10/worksheets/W10-Servo-Classwork.pdf" "$W10/worksheets/W10-Toggle-Classwork.pdf" assets/worksheets/
cp "$W10/web/week10_fourbar.html" "$W10/web/week10_servo.html" "$W10/web/week10_toggle.html" interactives/
W11="../In-Class Activities/Week 11 - Beams"
for n in beam_scales bars; do sips -s format jpeg -s formatOptions 82 -Z 1400 "$W11/previews/render_$n.png" --out assets/img/$n.jpg >/dev/null; done
cp "$W11/worksheets/W11-Diagrams-Classwork.pdf" "$W11/worksheets/W11-Bending-Classwork.pdf" "$W11/worksheets/W11-Deflection-Classwork.pdf" assets/worksheets/
cp "$W11/web/week11_sfd.html" "$W11/web/week11_bending.html" "$W11/web/week11_deflection.html" interactives/
echo "assets copied"
