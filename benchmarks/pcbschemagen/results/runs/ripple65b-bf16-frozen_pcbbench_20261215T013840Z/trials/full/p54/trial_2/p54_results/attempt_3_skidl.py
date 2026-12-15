from skidl import *

# ============================================================
# NETS
# ============================================================
vin      = Net("VBUS")     # USB 5V input
bat      = Net("BAT")      # Battery output (4.2V charge)
sys_net  = Net("SYS")      # System power output
vdd      = Net("VDD")      # 3.3V from BQ25895 REGN
gnd      = Net("GND")      # Ground
sda      = Net("SDA")      # I2C data
scl      = Net("SCL")      # I2C clock
dplus    = Net("DPLUS")    # USB D+
dminus   = Net("DMINUS")   # USB D-
sw       = Net("SW")       # Buck switching node
pmid     = Net("PMID")     # Power path output
stat     = Net("STAT")     # Charge status (open-drain out)
int_net  = Net("INT")      # Interrupt (open-drain out)
ilim     = Net("ILIM")     # Input current limit
ts       = Net("TS")       # Temperature sense
otg      = Net("OTG")      # Boost mode enable
ce       = Net("CE")       # Charge enable (active low)
qon      = Net("QON")      # BATFET control (active low)
dsel     = Net("DSEL")     # D+/D- detection enable
btst     = Net("BTST")     # Bootstrap
regn     = Net("REGN")     # Internal LDO output
shunt_gnd = Net("SHUNT_GND")  # INA226 VIN- side (load side of shunt)

# ============================================================
# IC INSTANCES
# ============================================================
u1 = Part("test", "BQ25895",    footprint="test:BQ25895")
u2 = Part("test", "INA226",     footprint="test:INA226")
u3 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# ============================================================
# BQ25895 CONNECTIONS
# ============================================================
u1[1]  += vin        # VBUS
u1[2]  += dplus      # D+
u1[3]  += dminus     # D-
u1[4]  += stat       # STAT
u1[5]  += scl        # SCL
u1[6]  += sda        # SDA
u1[7]  += int_net    # INT
u1[8]  += otg        # OTG
u1[9]  += ce         # CE
u1[10] += ilim       # ILIM
u1[11] += ts         # TS
u1[12] += qon        # QON
u1[13] += bat        # BAT
u1[14] += bat        # BAT
u1[15] += sys_net    # SYS
u1[16] += sys_net    # SYS
u1[17] += gnd        # PGND
u1[18] += gnd        # PGND
u1[19] += sw         # SW
u1[20] += sw         # SW
u1[21] += btst       # BTST
u1[22] += regn       # REGN
u1[23] += pmid       # PMID
u1[24] += dsel       # DSEL
u1[25] += gnd        # PGND (exposed pad)

# ============================================================
# INA226 CONNECTIONS (with shunt resistor in sense path)
# ============================================================
u2[1] += gnd         # A1 -> GND (address)
u2[2] += gnd         # A0 -> GND (address)
u2[3] += sda         # SDA
u2[4] += scl         # SCL
u2[5] += vdd         # VS (3.3V from REGN)
u2[6] += gnd         # GND
u2[7] += shunt_gnd   # VIN- (load side of shunt resistor)
u2[8] += bat         # VIN+ (supply side of shunt resistor = BAT)

# ============================================================
# TPD4E05U06 (USB ESD) CONNECTIONS
# ============================================================
u3[1]  += dplus      # D1+ -> USB D+
u3[2]  += dminus     # D1- -> USB D-
u3[3]  += gnd        # GND
u3[4]  += NC         # D2+ unused
u3[5]  += NC         # D2- unused
u3[6]  += NC         # NC
u3[7]  += NC         # NC
u3[8]  += gnd        # GND
u3[9]  += NC         # NC
u3[10] += NC         # NC

# ============================================================
# PASSIVE TEMPLATES
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# BATTERY SENSE SHUNT RESISTOR (BAT -> shunt -> GND)
# ============================================================
r_shunt = R_0805(value="10m")   # 10 mOhm current sense shunt
r_shunt[1] += bat               # supply side (VIN+)
r_shunt[2] += shunt_gnd         # load side (VIN-)

# ============================================================
# DECOUPLING CAPACITORS (100nF between supply and GND)
# ============================================================
c1 = C_0805(value="100nF")   # BQ25895 VBUS-PGND decoupling
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="100nF")   # BQ25895 REGN-GND decoupling
c2[1] += regn
c2[2] += gnd

c3 = C_0805(value="100nF")   # BQ25895 PGND decoupling
c3[1] += gnd
c3[2] += gnd

c4 = C_0805(value="100nF")   # INA226 VS-GND decoupling
c4[1] += vdd
c4[2] += gnd

c5 = C_0805(value="100nF")   # TPD4E05U06 GND decoupling
c5[1] += gnd
c5[2] += gnd

c6 = C_0805(value="1uF")     # BQ25895 REGN bypass (per datasheet)
c6[1] += regn
c6[2] += gnd

# ============================================================
# BUCK SWITCHING INDUCTOR (SW -> PMID)
# ============================================================
l1 = L_0805(value="10uH")    # Buck inductor between SW and PMID
l1[1] += sw
l1[2] += pmid

# ============================================================
# BOOTSTRAP CAPACITOR (SW -> BTST) for high-side gate driver
# ============================================================
c7 = C_0805(value="100nF")
c7[1] += sw
c7[2] += btst

# ============================================================
# BULK CAPACITORS
# ============================================================
c8 = C_0805(value="10uF")    # PMID bulk
c8[1] += pmid
c8[2] += gnd

c9 = C_0805(value="100uF")   # BAT bulk
c9[1] += bat
c9[2] += gnd

c10 = C_0805(value="10uF")   # SYS bulk
c10[1] += sys_net
c10[2] += gnd

# ============================================================
# I2C PULL-UP RESISTORS (4.7k to VDD)
# ============================================================
r_sda = R_0805(value="4.7k")
r_sda[1] += vdd
r_sda[2] += sda

r_scl = R_0805(value="4.7k")
r_scl[1] += vdd
r_scl[2] += scl

# ============================================================
# CONTROL PIN TERMINATIONS (BQ25895)
# ============================================================
# CE (active low) -> 100k pull-up to VDD (charge enabled)
r_ce = R_0805(value="100k")
r_ce[1] += vdd
r_ce[2] += ce

# QON (active low) -> 100k pull-up to VDD (BATFET on)
r_qon = R_0805(value="100k")
r_qon[1] += vdd
r_qon[2] += qon

# OTG (boost enable) -> 100k pull-down to GND (boost off)
r_otg = R_0805(value="100k")
r_otg[1] += gnd
r_otg[2] += otg

# DSEL (D+/D- detection enable) -> 100k pull-up to VDD
r_dsel = R_0805(value="100k")
r_dsel[1] += vdd
r_dsel[2] += dsel

# ILIM (input current limit) -> 100k pull-up to VDD (default)
r_ilim = R_0805(value="100k")
r_ilim[1] += vdd
r_ilim[2] += ilim

# TS (temperature sense) -> 100k pull-down to GND (no NTC)
r_ts = R_0805(value="100k")
r_ts[1] += gnd
r_ts[2] += ts

# STAT (open-drain output) -> 100k pull-up to VDD
r_stat = R_0805(value="100k")
r_stat[1] += vdd
r_stat[2] += stat

# INT (open-drain output) -> 100k pull-up to VDD
r_int = R_0805(value="100k")
r_int[1] += vdd
r_int[2] += int_net

# ============================================================
# ERC CHECK
# ============================================================
ERC()
