from Fighter import Fighter

f22 = Fighter("F-22A", 2414, "Lockheed Martin/Boeing")
f22.description()
print(f"{f22.mach():.2f}")
f22.updateSpeed(2500)
print(f"{f22.mach():.2f}")

su35 = Fighter("SU-35S", 2778, "United Aircraft Corporation")
su35.description()

