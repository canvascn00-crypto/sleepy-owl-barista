# Candidates — sleepy-owl-barista

- Slug: u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db ($2.01, paid top 5)
- Win rate at build: 5 / 721 ≈ 0.69% (field still growing) — low; subjective image task, screenshot first impression first, fast entry.
- Past winners: blind rounds are sealed; no past winner image could be inspected. Recorded honestly, not invented.
- Calibration: simulated scores are systematically optimistic (21/25 once placed 4,203/9,261), so scores below are discounted, judged on first-glance thumbnail readability, and the expected rank is wide.

## Candidates (both generated square, inspected enlarged)

- Candidate 1 — `candidates/media-generation-square-1-1-cozy-storybook-illu-0-2e25b016-91d1-4e5e-926d-2a2f9e93e2f3.webp`
  Tiny owl fills the frame, cream apron, both eyelids drooping half-closed,
  ruffled head feathers, open yawning beak; wing holds steel pitcher pouring
  a clear milk stream into a big foreground ceramic cup; foam heart is large,
  tilted and lopsided to one side — the crooked-heart joke reads at thumbnail
  size. Warm morning cafe, croissant/window props, no text, no watermark, no
  extra limbs. Simulated 8.2/10.
- Candidate 2 — `candidates/media-generation-square-1-1-charming-children-s-0-622502ff-c4b3-4929-bc00-562dca806115.webp`
  Green apron, one eye half-closed but expression reads grumpy rather than
  sleepy-cute; pour is clear, but the foam heart is near-symmetrical and
  polished, so the "first attempt" joke is weak; background busier (shelf,
  pencil in pocket, spoon, leaves). No text/watermark/extra limbs.
  Simulated 7.3/10.

## Pairwise comparison (judge weights: subject accuracy > sleepy charm > crooked-heart clarity > visual clarity > craft/colour)

- Subject accuracy: both show owl barista + apron + pouring steamed milk into
  a ceramic cup. Tie, slight edge 1 (subject larger in frame).
- Sleepy charm: 1 wins clearly — drooping lids plus yawn vs 2's grumpy stare.
- Crooked heart: 1 wins — big, tilted, off-centre; 2's heart looks practiced.
- Clarity: 1 wins — fewer competing props, cup and heart dominate foreground.
- Craft/colour: both warm painterly; 2 slightly crisper background detail,
  but that detail competes with the subject. Net: candidate 1.

## Selection

Candidate 1, converted to `artwork.png` (1024x1024 PNG, 687,143 bytes,
under 1 MiB; visually re-checked after conversion — heart, yawn, apron and
pour all intact). Simulated 8.2/10 (discounted); expected rank roughly
15-200 of 721+ — paid top 5 is a stretch at this field size, stated plainly.

## Test evidence

Ran `python3 -P -s main.py` twice: both wrote `/output/entry.png`,
1024x1024 PNG, 687,143 bytes, mode 0644, byte-identical to `artwork.png`
(sha256 e02458689b597f4c…).
