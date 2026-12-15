from skidl import *

# Define nets
TC_plus = Net("TC+")
TC_minus = Net("TC-")
VDD = Net("VDD")
GND = Net("GND")
VOUT = Net("VOUT")

# Instantiate AD8495
u1 = Part("test", "AD8495", footprint="test:AD8495")

# Connect thermocouple inputs
u1[8] += TC_plus   # +IN
u1[1] += TC_minus  # -IN

# Power connections
u1[7] += VDD       # +Vs
u1[3] += GND       # -Vs

# Output
u1[6] += VOUT      # OUT
u1[5] += VOUT      # SENSE to OUT

# Unused pins
u1[2] += NC        # REF
u1[4] += NC        # NC

# Decoupling capacitor
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += VDD
c1[2] += GND

ERC()
