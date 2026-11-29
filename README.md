# Toilet Trouble — Porcelain Club

A stylized, non-explicit 3D arcade precision game made with Python and Panda3D. Aim a stream into a hollow toilet bowl and compete for accuracy, points and consecutive hits.

## Windows
1. Install 64-bit Python 3.11.
2. Double-click SETUP_ENV.bat once.
3. Double-click PLAY.bat to start.

## Controls
- Mouse: aim. The cursor marks the requested direction, not the actual impact point.
- Left click: start a continuous round. Releasing the button does not stop the stream.
- R: retry; 1–3: select difficulty; Enter: next stage after finishing.
- M: toggle sound; Esc: exit.

## Visual redesign
Art Deco bathroom with navy glazed tiles, limestone terrazzo floor, brass fixtures, warm sconces, vanity and stylized mirror, potted plant, folded towels, custom rounded cistern and a concave porcelain bowl. The lanky stickman has a beanie, expressive face, varsity vest, gloves, articulated limbs and laced sneakers. Everything is modeled procedurally; no external models or textures are required. Short original synthesized sounds are created on first run.

## Challenge
Three stages increase coherent directional drift, pressure variation and steering inertia. The stream has flight time and cannot be paused once started. There is no predicted landing path. Aim actively against the drift. Bowl, rim and floor impacts are separately scored at 120 Hz; every emitted drop must resolve before the result screen.

## Tests
Run `python -m unittest -v test_physics` for engine-independent regression tests. The visual game requires Panda3D and a working graphics driver. The mirror is a stylized decorative surface, not a real-time reflection.
