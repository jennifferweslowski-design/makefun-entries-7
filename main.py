"""Seven-day desk-break plan, five minutes or less each day."""

from pathlib import Path

PLAN = """Seven-Day Desk-Break Plan (no equipment, stop if anything hurts)
Day 1 Neck and shoulders: 1 min slow neck half-circles each way, 2 min shoulder rolls, 2 min chest opener holding a doorframe.
Day 2 Eyes: 2 min look at something 6 metres away, 1 min slow blinks, 2 min figure-eight eye movements, head still.
Day 3 Posture: 2 min seated tall breathing, ribs down; 2 min shoulder-blade squeezes, 5-second holds; 1 min chin tucks.
Day 4 Wrists and hands: 1 min wrist circles, 2 min prayer stretch gently, 2 min finger spreads and fist squeezes.
Day 5 Hips and back: stand for 2 min marching in place, 2 min standing side bends, 1 min gentle seated spinal twists.
Day 6 Breathing reset: 4 min box breathing (in 4, hold 4, out 4, hold 4), 1 min long exhales, shoulders dropping.
Day 7 Full reset: 1 min each of neck rolls, chest opener, wrist circles, standing march, and slow breathing."""


def main() -> None:
    if len(PLAN) + 1 > 1000:
        raise ValueError("plan exceeds the character limit")
    missing = [d for d in range(1, 8) if f"Day {d} " not in PLAN]
    if missing:
        raise ValueError(f"plan is missing days: {missing}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PLAN + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
