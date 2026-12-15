from skidl import *

# ---------- Nets ----------
VDD   = Net("VDD")
GND   = Net("GND")
SENSE = Net("SENSE")
RESET = Net("RESET")

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Instantiate parts ----------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")

# Threshold divider (adjustable threshold)
r1 = R_0805(value="10k")   # top of divider
r2 = R_0805(value="10k")   # bottom of divider

# RESET pull-up
r3 = R_0805(value="10k")

# Decoupling + CT delay capacitor
c1 = C_0805(value="100nF") # VDD decoupling
c2 = C_0805(value="100nF") # CT delay programming

# ---------- IC connections (by pin number) ----------
u1[1] += RESET    # open-drain reset output
u1[2] += GND      # ground
u1[3] += VDD      # MR tied high (no manual reset)
u1[4] += c2[1]    # CT delay programming (capacitor to GND)
u1[5] += SENSE    # voltage sense input
u1[6] += VDD      # supply voltage

# ---------- Threshold divider: VDD -> r1 -> SENSE -> r2 -> GND ----------
VDD   += r1[1]
r1[2] += SENSE
SENSE += r2[1]
r2[2] += GND

# ---------- RESET pull-up to VDD ----------
RESET += r3[1]
r3[2] += VDD

# ---------- Decoupling: VDD <-> GND ----------
c1[1] += VDD
c1[2] += GND

# ---------- CT delay capacitor: CT <-> GND ----------
c2[2] += GND

ERC()
