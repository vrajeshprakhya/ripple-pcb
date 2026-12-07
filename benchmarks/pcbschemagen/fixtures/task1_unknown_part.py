# Grader smoke fixture: part not in the library. Expected reward 0.3 (runtime/ERC).
from skidl import *
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")
u1 = Part("test", "NO_SUCH_PART_XYZ", footprint="test:R_0805")
vin += u1[1]
ERC()
