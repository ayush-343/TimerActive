# ActivePhone AI Pose Coach

Real-time workout coach powered by Python, MediaPipe, and OpenCV. Three guided exercises are included for now:

- `pushups.py` monitors push-ups by tracking elbow bend and body alignment.
- `squats.py` monitors squats by tracking knee bend and upright torso.
- `curls.py` monitors dumbbell curls by tracking elbow flexion while keeping the upper arm vertical.

The app overlays a line along the key limb for the current rep:

- **Green line** – form is inside the target range.
- **Red line** – form falls outside the range, showing you where to adjust.

Each counter displays the current rep count, estimated joint angle, qualitative cues, and live FPS.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Run any exercise (press `Esc` to exit):

```bash
python3 pushups.py
python3 squats.py
python3 curls.py
```

## Project layout

```
ActivePhone/
├── pushups.py              # Push-up entry point
├── squats.py               # Squat entry point
├── curls.py                # Dumbbell curl entry point
├── requirements.txt        # Python dependencies
├── src/
│   ├── core/
│   │   ├── exercise_base.py    # Shared counter base
│   │   ├── geometry.py         # Angle helpers
│   │   ├── pose_estimator.py   # MediaPipe Pose wrapper
│   │   └── session.py          # Camera/session loop
│   └── exercises/
│       ├── pushup.py           # Push-up form logic
│       ├── squat.py            # Squat form logic
│       └── curl.py             # Dumbbell curl form logic
└── README.md
```

## Notes

- Make sure your webcam is unobstructed and your full body fits inside the frame.
- You can tweak angle thresholds inside `src/exercises/pushup.py`, `src/exercises/squat.py`, and `src/exercises/curl.py` to match your desired coaching style.
- The scripts were validated with `python3 -m py_compile` but cannot be fully exercised in this environment without a webcam.
