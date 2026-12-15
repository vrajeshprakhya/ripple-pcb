from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sense = Net("SENSE")
reset = Net("RESET")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate TPS3808
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# TPS3808 Pin Connections
u1[1] += reset      # RESET (Open-drain)
u1[2] += gnd        # GND
u1[3] += vdd        # MR (Manual Reset - pull high)
u1[4] += Net("CT")  # CT (Delay timing)
u1[5] += sense      # SENSE
u1[6] += vdd        # VDD

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Reset pull-up resistor (Open-drain output needs pull-up)
r_pullup = R_0805(value="10k")
r_pullup[1] += vdd
r_pullup[2] += reset

# Delay timing capacitor on CT pin
c_delay = C_0805(value="1uF")
c_delay[1] += Net("CT")
c_delay[2] += gnd

ERC()
