# Alexander Kielland - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,131,116 samples = 65.232 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 3.6 LU, max momentary -8.6 LUFS, max short-term -11.9 LUFS
- Stems: voice -13.3 LUFS, music -24.3 LUFS, sfx -32.5 LUFS (voice gain +7.72 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 6.37 dB, active (>0.1 dB) on 24.62 % of samples, >0.5 dB on 13.10 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.2 LUFS
  Loudness range:
    LRA:         3.6 LU
    Threshold: -34.2 LUFS
    LRA low:   -16.2 LUFS
    LRA high:  -12.6 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-3.20 | -10.9 | -20.5 | -42.3 | -20.4 | 9.5 | 8.9 | 5.3 |
| setting | 3.20-17.99 | -12.9 | -23.5 | -31.7 | -23.0 | 10.1 | 10.0 | 5.2 |
| action | 17.99-27.57 | -13.1 | -24.5 | -37.2 | -27.0 | 13.9 | 23.9 | 12.7 |
| burst (dropout) | 27.57-31.85 | -12.9 | -53.7 | -26.8 | -26.8 | 13.9 | 14.1 | 7.8 |
| return | 31.85-31.85 | - | - | - | - | 0.0 | nan | nan |
| bowl | 31.85-42.97 | -13.6 | -25.1 | -29.5 | -24.3 | 10.7 | 11.1 | 2.8 |
| consequence | 42.97-59.36 | -14.0 | -24.5 | -37.7 | -24.3 | 10.3 | 9.6 | 3.9 |
| callback | 59.36-65.23 | -16.5 | -27.7 | -38.1 | -27.3 | 10.8 | 10.0 | 5.1 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -11.2, setting -9.5, action -7.8, return +0.0, bowl -10.0, consequence -9.7, callback -14.5, dropout -7.8.

Rides (music only, dB): 2.90-3.40 s -3.0, 26.90-27.40 s -4.0, 61.60-62.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill into hook end, floating hotel |
| 3.60 | 108 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.20 | 246 | full band: theme A3-A4 (cymbal) under five huge legs / 212 aboard |
| 20.20 | 606 | action: storm + D6 crack, snare roll crescendo into the dead stop |
| 27.57 | 827 | DEAD STOP on broke - music silent through leg tearing away |
| 31.85 | 956 | warm return: soft pads/vibes on table analogy and lesson |
| 38.60 | 1158 | capsize: quiet music-box theme, distant structure only |
| 43.30 | 1299 | consequence: soft theme under survived / investigators |
| 59.60 | 1788 | callback: memorial golden, vibes melody, walking pizzicato bass, brushes |
| 64.55 | 1936 | final Bb chord on closest look, rings out to silence |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.3 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | North Sea wind and sea bed (hook-setting) | -29 | -29.0 | -42.3 | +0.00 |
| 2 | 3.196 | 95.9 | family_murmur | workers murmur on deck | -10 | -16.0 | -29.4 | +0.00 |
| 3 | 14.091 | 422.7 | warning_clank | 212 aboard: deck clank, lifeboat davits | -7 | -13.0 | -26.3 | +0.00 |
| 4 | 20.214 | 606.4 | squeeze_creak | D6 brace steel creaks under wave cycles | -9 | -15.0 | -28.3 | +0.00 |
| 5 | 23.264 | 697.9 | hands_strain | fatigue crack strain creak | -10 | -16.0 | -29.3 | +0.00 |
| 6 | 27.571 | 827.1 | amb_blast (bed, integrated) | storm wind and sea rumble bed (brace break / leg away) | -18 | -18.0 | -31.3 | +0.00 |
| 7 | 27.571 | 827.1 | impact_boom | brace impact boom, then quiet | -12 | -18.0 | -31.3 | +0.00 |
| 8 | 27.571 | 827.1 | release_clank | D6 brace snap crash | -10 | -16.0 | -29.3 | +0.00 |
| 9 | 28.035 | 841.0 | exploded_hit | other braces fail: steel groan | -6 | -12.0 | -25.3 | +0.00 |
| 10 | 29.535 | 886.0 | house_wreck | leg tearing away, heavy sea | -5 | -11.0 | -24.3 | +0.00 |
| 11 | 31.852 | 955.6 | amb_farm2 (bed, integrated) | quiet sea returns (table analogy to memorial) | -30 | -30.0 | -43.3 | +0.00 |
| 12 | 31.852 | 955.6 | cat_bell | table leg clink | -16 | -22.0 | -35.3 | +0.20 |
| 13 | 31.852 | 955.6 | empty_swell | table tipping swell | -10 | -16.0 | -29.3 | +0.00 |
| 14 | 35.583 | 1067.5 | empty_pop | table settling soft thud | -5 | -11.0 | -24.3 | +0.00 |
| 15 | 38.421 | 1152.6 | fall_whistle | listing rig, anchor cables snap whoosh | -6 | -12.0 | -25.3 | +0.00 |
| 16 | 42.567 | 1277.0 | doors_smash | capsize wash, then hushed sea | -5 | -11.0 | -24.3 | +0.00 |
| 17 | 42.965 | 1289.0 | survived_clank | memorial lights: quiet sea clanks | -11 | -17.0 | -30.3 | +0.00 |
| 18 | 45.919 | 1377.6 | chickens_gone | hushed memorial murmur, 123 lights | -13 | -19.0 | -32.6 | +0.00 |
| 19 | 59.363 | 1780.9 | crater_steps | footsteps by the memorial | -16 | -22.0 | -35.3 | +0.00 |
| 20 | 60.163 | 1804.9 | theatre_step | quiet footstep 2/3 by the memorial | -16 | -22.0 | -35.3 | +0.20 |
| 21 | 60.963 | 1828.9 | theatre_step | quiet footstep 3/3 by the memorial | -16 | -22.0 | -35.3 | +0.00 |
| 22 | 64.332 | 1929.9 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.3 | +0.30 |
