from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Power and Ground
u1[6] += vdd    # VDD
u1[2] += gnd    # GND

# Decoupling capacitor
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Voltage Sense Circuit
# Divider to scale 3.3V to ~0.4V reference
r_div1 = R_0805(value="47k")
r_div2 = R_0805(value="6.8k")
vdd += r_div1[1]
r_div1[2] += sense
sense += u1[5]   # SENSE pin
sense += r_div2[1]
r_div2[2] += gnd

# Delay Timing Capacitor
c_delay = C_0805(value="100nF")
u1[4] += c_delay[1] # CT pin
c_delay[2] += gnd

# Manual Reset (MR) - Tie to VDD to disable manual reset
u1[3] += vdd

# Reset Output (Open Drain)
r_pullup = R_0805(value="10k")
vdd += r_pullup[1]
r_pullup[2] += u1[1] # RESET pin
u1[1] += reset

ERC()
