from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate INA333 instrumentation amplifier
u1 = Part("test", "INA333", footprint="test:INA333")

# Connect INA333 pins
u1[3] += vinp   # Non-inverting input
u1[2] += vinn   # Inverting input
u1[7] += vdd    # Positive supply
u1[4] += gnd    # Negative supply / ground
u1[5] += vref   # Reference voltage for output common-mode
u1[6] += vout   # Output

# Gain-setting resistor between pins 1 and 8 (Rg)
r1 = R_0805(value="10k")
u1[1] += r1[1]
u1[8] += r1[2]

# Decoupling capacitor between VDD and GND
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
