from skidl import *

# Define nets
VINP = Net("VINP")
VINN = Net("VINN")
VREF = Net("VREF")
VDD  = Net("VDD")
GND  = Net("GND")
VOUT = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gain-setting resistor: 1k for gain ~101
rg = R_0805(value="1k")

# Decoupling capacitor
c1 = C_0805(value="100nF")

# INA333 instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")
u1[1] += rg[1]   # Rg terminal 1
u1[8] += rg[2]   # Rg terminal 2
u1[2] += VINN    # Inverting input
u1[3] += VINP    # Non-inverting input
u1[4] += GND     # Negative supply
u1[5] += VREF    # Reference voltage
u1[6] += VOUT    # Output
u1[7] += VDD     # Positive supply

# Decoupling: VDD to GND
c1[1] += VDD
c1[2] += GND

ERC()
