from skidl import *

# ---------------------------------------------------------------
# Nets (signals, power rails, ground)
# ---------------------------------------------------------------
vinp = Net("VINP")   # Non-inverting input  (bridge +)
vinn = Net("VINN")   # Inverting input      (bridge -)
vref = Net("VREF")   # Reference / bias input
vdd  = Net("VDD")    # +3.3V supply
gnd  = Net("GND")    # Ground
vout = Net("VOUT")   # Amplifier output

# ---------------------------------------------------------------
# Passives via TEMPLATE
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# Gain-setting resistor
#   INA333:  G = 1 + 100k / Rg
#   Rg = 1k  ->  G = 101
# ---------------------------------------------------------------
rg1 = R_0805(value="1k")

# ---------------------------------------------------------------
# Decoupling capacitors (100nF)
# ---------------------------------------------------------------
c1 = C_0805(value="100nF")   # VDD decoupling
c2 = C_0805(value="100nF")   # VREF bias/decoupling

# ---------------------------------------------------------------
# Instrumentation amplifier
# ---------------------------------------------------------------
u1 = Part("test", "INA333", footprint="test:INA333")
u1[1] += rg1[1]   # Rg terminal 1
u1[8] += rg1[2]   # Rg terminal 2
u1[2] += vinn     # Inverting input  (-)
u1[3] += vinp     # Non-inverting input (+)
u1[4] += gnd      # V-  (negative supply)
u1[5] += vref     # Ref (reference / bias)
u1[6] += vout     # OUT (output)
u1[7] += vdd      # V+  (positive supply)

# ---------------------------------------------------------------
# Decoupling connections
# ---------------------------------------------------------------
c1[1] += vdd
c1[2] += gnd

c2[1] += vref
c2[2] += gnd

ERC()
