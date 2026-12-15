from skidl import *

# ---------------------------------------------------------------
# Nets (power, ground, signals)
# ---------------------------------------------------------------
VINP = Net("VINP")   # Non-inverting input (bridge +)
VINN = Net("VINN")   # Inverting input (bridge -)
VREF = Net("VREF")   # Reference voltage (VDD/2)
VDD  = Net("VDD")    # Positive supply (3.3 V)
GND  = Net("GND")    # Ground
VOUT = Net("VOUT")   # Amplifier output

# ---------------------------------------------------------------
# Passive templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# INA333 instrumentation amplifier
#   Pin 1: Rg (gain terminal 1)
#   Pin 2: IN-  (inverting input)
#   Pin 3: IN+  (non-inverting input)
#   Pin 4: V-   (negative supply)
#   Pin 5: REF  (reference voltage)
#   Pin 6: OUT  (output)
#   Pin 7: V+   (positive supply)
#   Pin 8: Rg (gain terminal 2)
# ---------------------------------------------------------------
u1 = Part("test", "INA333", footprint="test:INA333")
u1[2] += VINN        # Inverting input
u1[3] += VINP        # Non-inverting input
u1[4] += GND         # Negative supply
u1[5] += VREF        # Reference voltage
u1[6] += VOUT        # Output
u1[7] += VDD         # Positive supply

# ---------------------------------------------------------------
# Gain-setting resistor: G = 1 + (100k / Rg) = 1 + 100k/1k = 101
# ---------------------------------------------------------------
rg = R_0805(value="1k")
rg[1] += u1[1]
rg[2] += u1[8]

# ---------------------------------------------------------------
# VREF bias network: divider from VDD to GND -> VDD/2 = 1.65 V
# ---------------------------------------------------------------
r1 = R_0805(value="100k")
r1[1] += VDD
r1[2] += VREF

r2 = R_0805(value="100k")
r2[1] += VREF
r2[2] += GND

# ---------------------------------------------------------------
# Decoupling capacitor for INA333 (VDD to GND)
# ---------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += VDD
c1[2] += GND

# ---------------------------------------------------------------
# Reference bypass capacitor (VREF to GND)
# ---------------------------------------------------------------
c2 = C_0805(value="100nF")
c2[1] += VREF
c2[2] += GND

ERC()
