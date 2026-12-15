from skidl import *

# ---------- Nets ----------
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")
rg   = Net("RG")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Instrumentation Amplifier ----------
u1 = Part("test", "INA333", footprint="test:INA333")
u1[1] += rg      # Rg terminal 1
u1[2] += vinn    # Inverting input (-)
u1[3] += vinp    # Non-inverting input (+)
u1[4] += gnd     # V- (negative supply)
u1[5] += vref    # REF (reference voltage)
u1[6] += vout    # OUT
u1[7] += vdd     # V+ (positive supply)
u1[8] += rg      # Rg terminal 2

# ---------- Gain-setting resistor ----------
# INA333: G = 1 + 100k / Rg  ->  Rg = 1k gives G = 101
r1 = R_0805(value="1k")
r1[1] += u1[1]
r1[2] += u1[8]

# ---------- Decoupling capacitors ----------
# 100 nF between VDD and GND (mandatory IC decoupling)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# 100 nF between VREF and GND (reference pin bypass)
c2 = C_0805(value="100nF")
c2[1] += vref
c2[2] += gnd

ERC()
