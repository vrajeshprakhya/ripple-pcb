from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
tc_plus = Net("TC+")
tc_minus = Net("TC-")
vout = Net("VOUT")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "AD8495", footprint="test:AD8495")

# Power Connections
u1[7] += vdd      # +Vs
u1[3] += gnd      # -Vs
u1[2] += gnd      # REF (Reference to GND for 0V offset)

# Input Connections
u1[8] += tc_plus  # +IN
u1[1] += tc_minus # -IN

# Output Connections
u1[6] += vout     # Output voltage
u1[5] += vout     # SENSE (Connect to OUT for normal operation)

# Unused Pins
u1[4] += NC       # NC pin

# Decoupling Capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
