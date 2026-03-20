# Simple Beam Optimization Script

# Sample beam data (stress in MPa, size in mm)
beams = [
    {"name": "Beam1", "stress": 250, "size": 300},
    {"name": "Beam2", "stress": 180, "size": 250},
    {"name": "Beam3", "stress": 150, "size": 230},
]

print("🔍 Original Beam Sizes:")
for b in beams:
    print(f"{b['name']} → {b['size']} mm")

# Optimization logic
for beam in beams:
    if beam["stress"] < 200:
        beam["size"] -= 50  # reduce size for efficiency

print("\n✅ Optimized Beam Sizes:")
for b in beams:
    print(f"{b['name']} → {b['size']} mm")