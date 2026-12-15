from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS")
dplus   = Net("D+")
dminus  = Net("D-")
gnd     = Net("GND")
bat     = Net("BAT")
bat_int = Net("BAT_INT")
sys     = Net("SYS")
sw      = Net("SW")
pmid    = Net("PMID")
btst    = Net("BTST")
vdd33   = Net("VDD33")
scl     = Net("SCL")
sda     = Net("SDA")
stat    = Net("STAT")
int_n   = Net("INT_N")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# TPD4E05U06 - USB ESD protection (channel 1 = D+/D-)
# ============================================================
u1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u1[1]  += dplus     # D1+ protected data line
u1[2]  += dminus    # D1- protected data line
u1[3]  += gnd       # GND
u1[4]  += NC        # D2+
u1[5]  += NC        # D2-
u1[6]  += NC        # NC
u1[7]  += NC        # NC
u1[8]  += gnd       # GND
u1[9]  += NC        # NC
u1[10] += NC        # NC

# ============================================================
# BQ25895 - Li-ion charger with power path
# ============================================================
u2 = Part("test", "BQ25895", footprint="test:BQ25895")
u2[1]  += vbus      # VBUS charger input
u2[2]  += dplus     # D+ (charger detection)
u2[3]  += dminus    # D- (charger detection)
u2[4]  += stat      # STAT open-drain output
u2[5]  += scl       # I2C clock
u2[6]  += sda       # I2C data
u2[7]  += int_n     # INT open-drain output
u2[8]  += gnd       # OTG (boost enable) -> disabled
u2[9]  += gnd       # CE (charge enable, active low) -> enabled
u2[10] += gnd       # ILIM (input current limit) -> default
u2[11] += NC        # TS (temperature sense, unused)
u2[12] += gnd       # QON (BATFET control, active low) -> enabled
u2[13] += bat_int   # BAT (charger side of shunt)
u2[14] += bat_int   # BAT (charger side of shunt)
u2[15] += sys       # SYS system output
u2[16] += sys       # SYS system output
u2[17] += gnd       # PGND
u2[18] += gnd       # PGND
u2[19] += sw        # SW switching node
u2[20] += sw        # SW switching node
u2[21] += btst      # BTST bootstrap
u2[22] += vdd33     # REGN internal 3.3V LDO output
u2[23] += pmid      # PMID power path output
u2[24] += gnd       # DSEL (D+/D- detection enable) -> disabled
u2[25] += gnd       # PGND exposed pad

# ============================================================
# INA226 - I2C power monitor
# ============================================================
u3 = Part("test", "INA226", footprint="test:INA226")
u3[1] += gnd        # A1 address pin -> GND
u3[2] += gnd        # A0 address pin -> GND
u3[3] += sda        # SDA
u3[4] += scl        # SCL
u3[5] += vdd33      # VS supply (2.7V-5.5V)
u3[6] += gnd        # GND
u3[7] += bat        # VIN- (load side of shunt = battery)
u3[8] += bat_int    # VIN+ (supply side of shunt = charger BAT)

# ============================================================
# Current-sense shunt: BAT_INT -> BAT (0.1 ohm)
# ============================================================
r_shunt = R_0805(value="0.1")
r_shunt[1] += bat_int
r_shunt[2] += bat

# ============================================================
# Power path inductor: SW -> PMID
# ============================================================
l1 = L_0805(value="1uH")
l1[1] += sw
l1[2] += pmid

# PMID feeds SYS rail
pmid += sys

# ============================================================
# Bootstrap capacitor: SW -> BTST
# ============================================================
c_bt = C_0805(value="100nF")
c_bt[1] += sw
c_bt[2] += btst

# ============================================================
# Decoupling capacitors (100nF per IC supply)
# ============================================================
# BQ25895 supply decoupling: VBUS -> GND
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

# BQ25895 REGN decoupling: VDD33 -> GND
c2 = C_0805(value="100nF")
c2[1] += vdd33
c2[2] += gnd

# BQ25895 REGN bulk: VDD33 -> GND
c3 = C_0805(value="1uF")
c3[1] += vdd33
c3[2] += gnd

# INA226 supply decoupling: VDD33 -> GND
c4 = C_0805(value="100nF")
c4[1] += vdd33
c4[2] += gnd

# ============================================================
# I2C pull-up resistors (4.7k) on SDA and SCL
# ============================================================
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd33
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd33
r_scl[2] += scl

ERC()
