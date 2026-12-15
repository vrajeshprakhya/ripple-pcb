from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
sw   = Net("SW")
fb   = Net("FB")
boot = Net("BOOT")

# --- IC: TPS54302 buck regulator ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd              # GND
u1[2] += sw               # SW
u1[3] += vin              # VIN
u1[4] += fb               # FB
u1[5] += NC               # EN floating -> defaults to enabled
u1[6] += boot             # BOOT

# --- Passives ---
R_0805  = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805  = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805  = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Feedback divider: Vout = 0.925 * (1 + R1/R2) ---
r1 = R_0805(value="27k")
r2 = R_0805(value="10k")
fb += r1[1]
r1[2] += r2[1]
r2[2] += gnd

# --- Inductor: SW -> VOUT ---
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += vout

# --- Catch diode: SW (anode) -> GND (cathode) ---
d1 = D_SOD123(value="BAT165")
d1[2] += sw      # anode
d1[1] += gnd     # cathode

# --- Input decoupling / bulk ---
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# --- Bootstrap capacitor: BOOT -> SW ---
c3 = C_0805(value="100nF")
c3[1] += boot
c3[2] += sw

# --- Output decoupling / bulk ---
c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

c5 = C_0805(value="10uF")
c5[1] += vout
c5[2] += gnd

ERC()
