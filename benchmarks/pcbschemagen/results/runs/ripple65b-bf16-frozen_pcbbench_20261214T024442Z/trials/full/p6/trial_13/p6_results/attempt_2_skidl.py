from skidl import *

# ---------- Nets ----------
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
sw   = Net("SW")
boot = Net("BOOT")
fb   = Net("FB")

# ---------- IC: TPS54302 buck regulator ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd               # GND
u1[2] += sw                # SW (switch node)
u1[3] += vin               # VIN (12 V supply)
u1[4] += fb                # FB (feedback)
u1[5] += NC                # EN left floating -> defaults enabled
u1[6] += boot              # BOOT

# ---------- Passive templates ----------
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805   = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805   = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ---------- Input: decoupling + bulk ----------
c1 = C_0805(value="100nF") # 100 nF HF decoupling at VIN pin
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")  # input bulk
c2[1] += vin
c2[2] += gnd

# ---------- Bootstrap capacitor (BOOT -> SW) ----------
c3 = C_0805(value="100nF")
c3[1] += boot
c3[2] += sw

# ---------- Inductor: SW -> VOUT ----------
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# ---------- Output: bulk + ceramic filtering ----------
c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vout
c5[2] += gnd

# ---------- Feedback divider: VOUT = 0.8*(1 + R1/R2) ----------
r1 = R_0805(value="68k")
r1[1] += vout
r1[2] += fb

r2 = R_0805(value="22k")
r2[1] += fb
r2[2] += gnd

# ---------- Catch diode: SW (anode) -> GND (cathode) ----------
d1 = D_SOD123(value="BAT165")
d1[1] += sw
d1[2] += gnd

ERC()
