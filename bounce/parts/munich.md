# Parts made for the Lasse Viren story (true story 4)

Kit: `bounce/render/munich_kit.py`. Places: `bounce/render/setlib/`. Sizes and words: `bounce/parts/munich.json`. People: `tools/munich_cast.py`. Staging: `bounce/tools/munich_stage.py`. Example: `examples/true4/`.

Screen left is +x and the camera stands at +y.

| Place | What is there |
|---|---|
| `munich_track` | The running track of `tokyo_track` with the tent roof of Munich behind it. Hang `munich_sign` or `montreal_sign` over the far stand at (0, -103.5, 24), scale 0.9. |
| `finland_snow` | A red police station in snowy woods, front wall at y -14, a path in front (add the prop `snowfall`). |
| `montreal_road` | A marathon road through a big city, x -8 to 8, with barriers and people. |

| Thing | Use |
|---|---|
| `record_27`, `lasse_board` | Boards with the time and the name. |
| `jump_bar` | High jump: the bar is at z 6.2, the soft mat lies behind it. Somebody who faces us jumps backwards over it. |

People: Lasse is `fall_runner` (from `tools/rome_cast.py`), `lasse_police`, `munich_champ` (the champion), `munich_run1` to `munich_run3`, `flop_jumper`.

`munich_stage.py` also has `flat` (lying on the track), `PUSH` (head up, face to us), `medals` (they pop up one by one) and `tape`.
