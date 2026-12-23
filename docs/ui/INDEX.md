# UI design pass · before / after index (R-39)

All screenshots captured with headless Microsoft Edge from
`uv run bbx demo --scenario all --seed 0 --serve` at **1280** and **375** widths.
The four screens are: judge-builder (initial), posterior main (post-seal final probe),
change warning (hidden switch, probe 5 warning), and reveal (opened box).

| screen | widths | before | after | one line on what changed |
|---|---|---|---|---|
| Judge builder | 1280 / 375 | `before-judge-builder-1280.png`, `before-judge-builder-375.png` | `after-judge-builder-1280.png`, `after-judge-builder-375.png` | Central tokens, clear secondary Demo layout vs primary SEAL, 44px controls, readable focus/disabled states. |
| Posterior main | 1280 / 375 | `before-posterior-main-1280.png`, `before-posterior-main-375.png` | `after-posterior-main-1280.png`, `after-posterior-main-375.png` | Single primary Predict action; secondary navigation/Reveal, warning switch, tokenized type/spacing, non-colour path line styles/glyphs. |
| Change warning | 1280 / 375 | `before-change-warning-1280.png`, `before-change-warning-375.png` | `after-change-warning-1280.png`, `after-change-warning-375.png` | Warning is a structured banner with icon-free text + left rule + warning background, not colour alone; hierarchy stays intact at 375. |
| Reveal | 1280 / 375 | `before-reveal-1280.png`, `before-reveal-375.png` | `after-reveal-1280.png`, `after-reveal-375.png` | Consistent board tokens, striped unresolved cells plus dashed outline and text, primary Build another, readable score grid at both widths. |

## Checklist

- [x] **Hierarchy / one primary action per screen:** judge-builder SEAL; main Predict (Test prediction/Back/Reveal secondary, Flip hidden switch warning); change Next probe; reveal Build another.
- [x] **Type scale + spacing scale + tokens in one place:** all colour, type, spacing, radius and control tokens live in `:root` in `bbx/ui/index.html`; no raw hex outside `:root`.
- [x] **Contrast:** text on bg 17.22:1; muted on surface 11.61:1; subtle on strong 6.94:1; primary on surface 12.48:1; warning text 9.66:1; button/semantic inks 8.90–12.25:1 (all ≥ 4.5:1).
- [x] **Horizontal fit at 375:** CDP reports `scrollWidth == innerWidth == 375` on all four screens; no clipped or overflowing content.
- [x] **State never carried by colour alone:** candidate paths have distinct line styles + glyphs; selected tool has ✓ + aria-pressed; unresolved cells have stripes + dashed outline + explanatory text; warning has explicit wording.
- [x] **`prefers-reduced-motion` honoured:** CSS motion duration override present; canvas playback jumps to the final frame when reduced motion is requested.
- [x] **Console errors `[]`:** verified at 1280 and 375 during the scripted before/after captures.
- [x] **First load < 2 s locally:** measured 59 ms (1280) and 28 ms (375) in the headless capture harness.
- [x] **60 fps on the demo laptop:** measured 127 fps rAF cadence over 2.2 s at 1280×800 with the flight overlay animating (local Chromium on the demo laptop, 21 Dec, integrator; 80 fps at 758×426) — `progress/deepseek.md`.
- [ ] **Non-reader operates judge-builder without help:** not independently observed here; builder flow is three labeled tools, numbered slots, one Demo layout shortcut, and one SEAL action.

*This file's checklist **is** the R-39 checklist the ladder refers to (audit A14: there is no separate PR
checklist). The 60 fps item was measured 21 Dec on the demo laptop by the integrator; the non-reader
item stays open until a person who has not read the docs operates the builder.*
