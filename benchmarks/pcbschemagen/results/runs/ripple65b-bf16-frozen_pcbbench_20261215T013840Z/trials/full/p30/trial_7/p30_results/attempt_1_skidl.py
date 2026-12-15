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

# Output connections
u1[6] += VOUT      # OUT
u1[5] += VOUT      # SENSE to OUT (normal operation)

# NC pins
u1[4] += NC        # NC pin

# REF pin: connect a capacitor to GND for offset stability
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_ref = C_0805(value="1uF")
u1[2] += c_ref[1]
c_ref[2] += GND

# Decoupling capacitor
c_decoupling = C_0805(value="100nF")
c_decoupling[1] += VDD
c_decoupling[2] += GND

ERC()
