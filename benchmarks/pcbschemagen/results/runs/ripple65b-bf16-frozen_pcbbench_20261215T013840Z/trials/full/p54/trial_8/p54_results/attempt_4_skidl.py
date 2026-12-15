from skidl import *

# ---------- Nets ----------
vbus   = Net("VBUS")
dplus  = Net("DPLUS")
dminus = Net("DMINUS")
gnd    = Net("GND")
bat    = Net("BAT")
sys    = Net("SYS")
sda    = Net("SDA")
scl    = Net("SCL")
vdd33  = Net("VDD33")   # BQ25895 REGN output (3.3V)
sw     = Net("SW")
btst   = Net("BTST")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- USB ESD protection ----------
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1]  += dplus
esd1[2]  += dminus
esd1[3]  += gnd
esd1[4]  += NC
esd1[5]  += NC
esd1[6]  += NC
esd1[7]  += NC
esd1[8]  += gnd
esd1[9]  += NC
esd1[10] += NC

# ---------- BQ25895 charger ----------
u1 = Part("test", "BQ25895", footprint="test:BQ25895")
u1[1]  += vbus
u1[2]  += dplus
u1[3]  += dminus
u1[4]  += NC
u1[5]  += scl
u1[6]  += sda
u1[7]  += NC
u1[8]  += NC
u1[9]  += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += bat
u1[14] += bat
u1[15] += sys
u1[16] += sys
u1[17] += gnd
u1[18] += gnd
u1[19] += sw
u1[20] += sw
u1[21] += btst
u1[22] += vdd33
u1[23] += NC
u1[24] += NC
u1[25] += gnd

# ---------- INA226 power monitor ----------
u2 = Part("test", "INA226", footprint="test:INA226")
u2[1] += gnd
u2[2] += gnd
u2[3] += sda
u2[4] += scl
u2[5] += vdd33
u2[6] += gnd
u2[7] += shunt_lo
u2[8] += shunt_hi

# ---------- Current-sense shunt (0.1 ohm) between BAT and GND ----------
shunt_hi = Net("SHUNT_HI")
shunt_lo = Net("SHUNT_LO")
r_shunt = R_0805(value="0.1")
r_shunt[1] += shunt_hi
r_shunt[2] += shunt_lo
shunt_hi += bat
shunt_lo += gnd

# ---------- I2C pull-ups ----------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd33 += r_sda[1], r_scl[1]
sda   += r_sda[2]
scl   += r_scl[2]

# ---------- Decoupling capacitors ----------
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd33
c2[2] += gnd

# ---------- Bulk input capacitor ----------
c3 = C_0805(value="10uF")
c3[1] += vbus
c3[2] += gnd

# ---------- Bootstrap capacitor (SW <-> BTST) ----------
c4 = C_0805(value="100nF")
c4[1] += sw
c4[2] += btst

# ---------- Buck inductor ----------
l1 = L_0805(value="4.7uH")
l1[1] += sw
l1[2] += bat

ERC()
