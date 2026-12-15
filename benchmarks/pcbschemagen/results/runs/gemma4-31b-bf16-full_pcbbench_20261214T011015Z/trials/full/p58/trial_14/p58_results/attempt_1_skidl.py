from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC Instance
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# IC Connections
u1[6] += vdd        # VDD
u1[2] += gnd        # GND
u1[5] += sense      # SENSE
u1[1] += reset      # RESET (Open-drain)
u1[4] += Net("CT")  # CT (Delay timing)
u1[3] += NC         # MR (Manual Reset - internally pulled to VDD)

# Decoupling Capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reset Pull-up Resistor
r_pullup = R_0805(value="10k")
r_pullup[1] += vdd
r_pullup[2] += reset

# Delay Timing Capacitor (Sets the reset timeout)
c_delay = C_0805(value="1uF")
c_delay[1] += Net("CT")
c_delay[2] += gnd

ERC()
