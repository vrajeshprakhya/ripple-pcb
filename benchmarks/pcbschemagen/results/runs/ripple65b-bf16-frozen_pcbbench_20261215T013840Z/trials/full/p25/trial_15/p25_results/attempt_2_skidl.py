from skidl import *

# Nets
VIN   = Net("VIN")
VDD   = Net("VDD")
GND   = Net("GND")
VREF  = Net("VREF")
VOUT  = Net("VOUT")
n1    = Net("N1")   # internal node between R1 and R2

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Resistors
r1     = R_0805(value="10k")    # R1
r2     = R_0805(value="10k")    # R2
r3     = R_0805(value="100k")   # VREF top
r4     = R_0805(value="100k")   # VREF bottom
rbias  = R_0805(value="100k")   # +IN to VREF bias

# Capacitors
c1     = C_0805(value="1uF")    # C1 (N1 to GND)
c2     = C_0805(value="1uF")    # C2 (+IN to GND)
c3     = C_0805(value="10uF")   # VREF bypass
cin    = C_0805(value="1uF")    # Input coupling
cdec   = C_0805(value="100nF")  # VDD decoupling

# --- Connections ---
# Input coupling and RC network
VIN   += cin[1]
cin[2] += r1[1]
r1[2]  += n1
n1     += r2[1]
r2[2]  += u1[3]          # +IN

# C1 from N1 to GND
c1[1] += n1
c1[2] += GND

# C2 from +IN to GND
c2[1] += u1[3]
c2[2] += GND

# DC bias for +IN
rbias[1] += u1[3]
rbias[2] += VREF

# Op-amp power
u1[5] += VDD             # V+
u1[2] += GND             # V-

# Output and unity-gain feedback
u1[1] += VOUT            # OUT
VOUT  += u1[4]           # -IN (feedback)

# VREF divider
VDD  += r3[1]
r3[2] += VREF
VREF += r4[1]
r4[2] += GND

# VREF bypass capacitor
c3[1] += VREF
c3[2] += GND

# Decoupling capacitor
cdec[1] += VDD
cdec[2] += GND

ERC()
