<p align="right"><a href="2026-08-18-repository-audit.zh.md"><img src="../assets/lang-en.svg" alt="English · 切换到中文" height="34"></a></p>

<sub>[🏠 Home](../../README.md) › [🧭 Docs](../README.md) › [📅 Journal](README.md) › Aug 18, 2026</sub>

# Aug 18, 2026 · Repository audit: the docs understated the rover

> 🧹 **In short:** Compared the documents with reality and corrected them.

No hardware and no runtime behavior changed in this session. The whole repository
was read end to end against what had actually happened on the rover, and the
documentation was corrected where the two disagreed. Every disagreement pointed
the same way: **the repository claimed less than the rover had done.**

## The finding that mattered most

The August 16 devlog opened with this sentence:

> Nothing was physically re-tested, so every change below is recorded as
> implemented but unverified.

Further down, the same file contained a section titled *Verification session —
same day*, with a table in which every row passed.

The opening paragraph had been written before the rover session and was never
revisited afterwards. For two days the most important log in the repository began
by denying its own results — and it is the paragraph a reader sees first.

**Lesson:** a document written in two sittings needs a re-read of the first
sitting before it is committed. The failure mode is not writing something false;
it is writing something that was true at 2pm and committing it at 8pm.

## The ground drive was never recorded

Across the README, `docs/hardware.md`, `docs/wiring.md`, `docs/setup.md`,
`docs/roadmap.md`, `tests/README.md`, and the August 16 devlog, every description
of the August 16 verification said the wheels were lifted. One item on three
separate to-do lists read *"move from wheels-lifted testing to a controlled
ground drive."*

That had already happened. On August 16, tests 1–6 ran with the wheels lifted, and
then `test_gamepad_all_motors.py` was run **on the ground**: an indoor wood floor,
30% PWM, about ten continuous minutes of driving. Forward, backward, stop, and both
spin turns all behaved on the floor as they had in the air. The rover rotates in
place cleanly under real friction. And the disconnect fail-safe — powering the
controller off mid-drive — was triggered on the ground, with the rover carrying its
own weight and real momentum, not with four wheels free-spinning in the air.

That last point is the strongest safety result the project has, and the repository
was filing it as a weaker one.

**Lesson:** the same habit that produced the lost turning date produced this. If a
session is not written up before the tools are put away, the record drifts toward
whatever the previous session said. Test, then write, in that order, in the same
sitting.

## What "no drift" is and is not

No drift was noticed during the ten-minute drive. That observation has been
recorded — and explicitly fenced.

The operator was steering the whole time. A human holding a stick corrects a slow
drift without noticing they are doing it, which means the loop was closed by the
driver, not by the machine. "No drift observed while being driven" is not
"tracks straight open-loop."

Establishing the real result needs its own test: a fixed distance, the forward
command held, no steering correction, and the lateral deviation measured rather
than eyeballed. That test is now a Phase 1 item. Its outcome decides how much of
the Phase 3 case for PID rests on straight-line tracking versus on odometry and
repeatable distances — and it is worth knowing before building the argument
around it.

## Stale comments in the code

`rover_pins.py` still described `turn_left()` and `turn_right()` as awaiting a
confirmation run, and the module docstring of `test_gamepad_all_motors.py` listed
all three August 16 changes as unverified. Both were written the morning of the
16th and were obsolete by that evening.

Docstrings that carry verification status are genuinely useful — the status is
right next to the pin values it applies to. But they age exactly like
documentation, and they are easy to forget because they live in files that are
opened to be run, not to be read.

## Corrections applied

| File | Correction |
|---|---|
| `docs/devlog/2026-08-16-...md` | Opening paragraph corrected; ground drive and its details added to the verification table; a note left in place explaining what the paragraph used to say |
| `README.md` | Ground-driving row added to both status tables; turning and fail-safe rows made specific; test-table note corrected to exclude `test_gamepad_motor_left.py`; ground-drive results added to the verification boundary; a new "observed but not yet measured" section for the straight-line question; milestone trail and next actions updated |
| `tests/README.md` | Entry 7 marked as the ground-drive test; wheels-lifted/ground split stated; the stale "awaits a run" boundary removed |
| `docs/wiring.md` | Turn-row boundary rewritten: both the pin combination and the stick region are now confirmed |
| `docs/hardware.md` | New verified-behavior section for the August 16 ground drive |
| `docs/setup.md` | Driving status updated with ground drive and the unmeasured straight-line item |
| `docs/roadmap.md` | Ground drive checked off with its conditions; straight-line measurement added as a new open item; closing summary corrected |
| `tests/rover_pins.py` | `turn_left()` / `turn_right()` docstrings updated |
| `tests/test_gamepad_all_motors.py` | Module docstring updated; ground-drive status and a run-in-the-air-first warning added |

The August 10 devlog was deliberately left untouched. It is an accurate record of
what was true on August 10, including its correct statement that turning was
implemented but not yet verified. A log is a record of a day, not a live status
page.

## Empty scaffolding removed

Eleven directories existed containing nothing but a `.gitkeep`: six under `src/`,
plus `scripts/`, `references/`, `hardware/datasheets/`, `hardware/diagrams/`, and
five topic folders under `notes/`. They were created on day one as a plan.

A repository whose stated principle is *document what physically happened* should
not ship a `src/vision/` before it has a camera. The folders were removed and will
be created when there is something to put in them. The README's repository map was
already drawn without them, so the map is now accurate as written.

## What this audit is worth

Finding that your own documentation understated your work is a more useful
outcome than finding it overstated it, but only slightly — both are the same
defect, which is that the record and the machine were allowed to drift apart. The
fix is procedural, not textual: **write the session up before leaving the bench.**

---

<p align="center"><sub><a href="2026-08-16-safety-and-shared-modules.md">← Previous</a> &nbsp;·&nbsp; <a href="README.md">📅 Journal</a> &nbsp;·&nbsp; <a href="2026-08-18-sensor-planning.md">Next →</a></sub></p>
