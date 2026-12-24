# Thumbnail rules (OopsMyBusiness), Dec 2026

1. One idea, one hero object. Hero fills 40-60% of the frame.
2. Max 3 words. They add a hook; they never repeat the title.
3. Real-looking hero: real photo (licensed, credited) or a Blender render (`t3d/b3d.py`). No flat drawings.
4. Strong colour contrast: warm object on a cool background, white + yellow words with a thick dark outline.
5. Keep the bottom-right 330x130 px clear (video timer). Nothing important within 40 px of any edge.
6. Test at 356 px and 120 px, on white and on dark. If the idea is not clear at 120 px, redo it.
7. Show change by size: big vs small, full vs broken, then vs now.
8. Make 3 different ideas per long video, not 3 colours of one idea. Test them in YouTube Studio (desktop, "A/B Testing").
9. Every number shown must be in the script with a source. Do not promise what the video does not show.
10. No celebrity faces, no copied pack art, no changed photos of real people. Small OMB badge only.
11. Export 1920x1080 JPG under 2 MB.

Evidence: vidIQ study of 500 breakout videos (July 2026): 69% had a face, 56% high contrast, 89% at least one, only 5% exaggerated expressions.

Tools: `pip install bpy` in a venv, `b3d.py` (biscuit, coin, light, shadow catcher), `thumb_p2.py` (words, badge, small-size sheet).

## Same look inside the video (owner asked, 24 Dec 2026)
Use the 3D cover style in the video and reels too. `parleg/t3d/props.py <name>` renders the sprites (biscuit, tumble, coin, packet, sack, scale, chai, factory, shop, people, breaking biscuit); `parleg/kit3d.py` puts them into the scenes. Text = Anton with thick dark outline; backgrounds = one strong colour with a soft floor. Build new props per topic.
