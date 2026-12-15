from skidl import *

# ---------- Nets ----------
vin  = Net("VIN")     # 12V input
vout = Net("VOUT")    # 3.3V regulated output
gnd  = Net("GND")     # common ground
sw   = Net("SW")      # switch node
boot = Net("BOOT")    # bootstrap node
fb   = Net("FB")      # feedback node

# ---------- Part templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- IC: TPS54302 buck regulator ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW  -> switch node
u1[3] += vin          # VIN -> 12V input
u1[4] += fb           # FB  -> feedback divider
u1[5] += NC           # EN  -> floating (defaults enabled)
u1[6] += boot         # BOOT -> bootstrap cap

# ---------- Feedback divider: VOUT = 0.925 * (1 + R1/R2) ----------
r1 = R_0805(value="10k")   # upper leg: FB -> VOUT
r2 = R_0805(value="4.7k")  # lower leg: FB -> GND
fb    += r1[1]
r1[2] += vout
r2[1] += fb
r2[2] += gnd

# ---------- Buck inductor: SW -> VOUT ----------
l1 = L_0805(value="4.7uH")
sw  += l1[1]
l1[2] += vout

# ---------- Decoupling / support capacitors ----------
# Input decoupling: VIN -> GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Bootstrap capacitor: BOOT -> SW
c2 = C_0805(value="100nF")
c2[1] += boot
c2[2] += sw

# Output decoupling: VOUT -> GND
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

ERC()
