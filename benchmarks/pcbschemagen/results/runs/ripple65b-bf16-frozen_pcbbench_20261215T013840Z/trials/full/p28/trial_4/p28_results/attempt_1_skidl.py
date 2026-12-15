from skidl import *

# ---- Nets ----
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vdd  = Net("VDD")
gnd  = Net("GND")
vout = Net("VOUT")

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Gain-setting resistor Rg (between pins 1 and 8) ----
rg1 = R_0805(value="1k")

# ---- INA333 instrumentation amplifier ----
u1 = Part("test", "INA333", footprint="test:INA333")
u1[1] += rg1[1]      # Rg terminal 1
u1[2] += vinn        # Inverting input
u1[3] += vinp        # Non-inverting input
u1[4] += gnd         # V- (negative supply)
u1[5] += vref        # Ref (reference voltage)
u1[6] += vout        # OUT
u1[7] += vdd         # V+ (positive supply)
u1[8] += rg1[2]      # Rg terminal 2

# ---- VREF bias: VDD/2 via 10k/10k divider ----
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vdd += r1[1]
r1[2] += vref
vref += r2[1]
r2[2] += gnd

# ---- VREF bypass capacitor ----
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

# ---- Supply decoupling (100nF between VDD and GND) ----
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

ERC()
