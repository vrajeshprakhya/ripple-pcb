from skidl import *

# ---------------- Nets ----------------
VINP = Net("VINP")
VINN = Net("VINN")
VREF = Net("VREF")
VDD  = Net("VDD")
GND  = Net("GND")
VOUT = Net("VOUT")

# ---------------- IC: INA333 instrumentation amplifier ----------------
u1 = Part("test", "INA333", footprint="test:INA333")

# Differential inputs
u1[2] += VINN          # Inverting input (-)
u1[3] += VINP          # Non-inverting input (+)

# Power supply
u1[4] += GND           # V- (negative supply)
u1[7] += VDD           # V+ (positive supply)

# Reference / bias input
u1[5] += VREF          # Ref pin sets output DC offset

# Output
u1[6] += VOUT          # OUT

# ---------------- Gain-setting resistor: G = 1 + 100k/Rg ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
rg = R_0805(value="1k")   # Gain = 1 + 100k/1k = 101
rg[1] += u1[1]            # Rg terminal 1
rg[2] += u1[8]            # Rg terminal 2

# ---------------- Decoupling: 100nF between VDD and GND ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += VDD
c1[2] += GND

ERC()
