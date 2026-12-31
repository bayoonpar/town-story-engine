# Sound effect sources

- `step_*`, `hit_*`, `punch*`, `metal*`, `wood_knock`, `plate`, `cloth`, `door_*`, `ui_*`: Kenney "Impact Sounds", "RPG Audio", "Interface Sounds" (kenney.nl), CC0 1.0 public domain.
- `bodyfall_*`, `whoosh_*`, `bird_*`, `fire_alarm`, `bus_pass`, `amb_*`: BigSoundBank.com (Joseph Sardin), royalty-free, free for commercial use. Do not resell the raw sounds.
- `quack_*`: made from scratch with Python for this project (no outside recording).
- `bubbles`, `water_rush`, `glass_tink`, `peep`, `plug_pop`, `squeak`: made from scratch with `bounce/tools/make_swim_sfx.py` (no outside recording).
- `ref_whistle_*`, `crowd_sing_*`: made from scratch with `bounce/tools/make_football_sfx.py` (no outside recording).
- `bell_ring_*`, `ice_knock_*`, `roar_*`, `gulp_*`: made from scratch with `bounce/tools/make_boxing_sfx.py` (no outside recording).
- `snore_*`, `alarm_clock_*`: made from scratch with `bounce/tools/make_true_sfx.py` (no outside recording).

Rebuild with `python bounce/tools/build_sfx_lib.py <kenney_extract_dir> <bigsoundbank_mp3_dir>`.
