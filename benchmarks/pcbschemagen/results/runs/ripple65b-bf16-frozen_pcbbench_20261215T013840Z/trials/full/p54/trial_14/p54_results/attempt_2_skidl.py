from skidl import *

# ==================== NETS ====================
vbus        = Net("VBUS")
dplus_in    = Net("D+")
dminus_in   = Net("D-")
dplus_prot  = Net("D+_PROT")
dminus_prot = Net("D-_PROT")
gnd         = Net("GND")
bat_pos     = Net("BAT_POS")   # Charger BAT pin (pre-shunt)
bat         = Net("BAT")       # Battery terminal (post-shunt)
sys_net     = Net("SYS")
vsw         = Net("SW")
btst        = Net("BTST")
regn        = Net("REGN")
pmid        = Net("PMID")
sda         = Net("SDA")
scl         = Net("SCL")

# ==================== TEMPLATES ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ==================== BQ25895 CHARGER ====================
u1 = Part("test", "BQ25895", footprint="test:BQ25895")
u1[1]  += vbus          # VBUS input (5V)
u1[2]  += dplus_prot    # D+ (protected)
u1[3]  += dminus_prot   # D- (protected)
u1[4]  += NC            # STAT (unused)
u1[5]  += scl           # SCL
u1[6]  += sda           # SDA
u1[7]  += NC            # INT (unused)
u1[8]  += gnd           # OTG (disabled)
u1[9]  += gnd           # CE (active low -> charge enabled)
u1[10] += gnd           # ILIM (input current limit)
u1[11] += r_ts[1]       # TS (battery temp sense) -> via resistor
u1[12] += gnd           # QON (active low -> BATFET enabled)
u1[13,14] += bat_pos    # BAT output (pre-shunt)
u1[15,16] += sys_net    # SYS output
u1[17,18] += gnd        # PGND
u1[19,20] += vsw        # SW switching node
u1[21] += btst          # BTST bootstrap
u1[22] += regn          # REGN 3.3V LDO output
u1[23] += pmid          # PMID power path output
u1[24] += regn          # DSEL (enable D+/D- detection)
u1[25] += gnd           # PGND exposed pad

# ==================== TPD4E05U06 ESD ====================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += dplus_in      # D1+ raw USB D+
u2[2]  += dminus_in     # D1- raw USB D-
u2[3]  += gnd           # GND
u2[4]  += dplus_prot    # D2+ protected D+
u2[5]  += dminus_prot   # D2- protected D-
u2[6]  += NC
u2[7]  += NC
u2[8]  += gnd           # GND
u2[9]  += NC
u2[10] += NC

# ==================== INA226 MONITOR ====================
u3 = Part("test", "INA226", footprint="test:INA226")
u3[1] += gnd            # A1 (address -> 0x40)
u3[2] += gnd            # A0 (address -> 0x40)
u3[3] += sda            # SDA
u3[4] += scl            # SCL
u3[5] += regn           # VS (3.3V supply)
u3[6] += gnd            # GND
u3[7] += bat            # VIN- (battery side of shunt)
u3[8] += bat_pos        # VIN+ (charger side of shunt)

# ==================== BATTERY SHUNT (INA226) ====================
r_shunt = R_0805(value="1k")
r_shunt[1] += bat_pos   # Charger BAT side
r_shunt[2] += bat       # Battery terminal side

# ==================== TS BIAS RESISTOR ====================
r_ts = R_0805(value="10k")
r_ts[1] += u1[11]       # TS pin
r_ts[2] += gnd          # to GND

# ==================== DECOUPLING CAPACITORS ====================
# VBUS decoupling (high dv/dt from charger switch)
c1 = C_0805(value="10uF")
c1[1] += vbus
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vbus
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vbus
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vbus
c4[2] += gnd

# REGN bypass (1uF per datasheet)
c5 = C_0805(value="1uF")
c5[1] += regn
c5[2] += gnd

# SYS output cap
c6 = C_0805(value="10uF")
c6[1] += sys_net
c6[2] += gnd

# BAT output cap
c7 = C_0805(value="10uF")
c7[1] += bat
c7[2] += gnd

# PMID output cap
c8 = C_0805(value="10uF")
c8[1] += pmid
c8[2] += gnd

# Bootstrap cap (SW <-> BTST)
c9 = C_0805(value="100nF")
c9[1] += vsw
c9[2] += btst

# ==================== CHARGER INDUCTOR ====================
l1 = L_0805(value="4.7uH")
l1[1] += vbus
l1[2] += vsw

# ==================== I2C PULL-UPS ====================
r1 = R_0805(value="4.7k")
r1[1] += regn
r1[2] += sda

r2 = R_0805(value="4.7k")
r2[1] += regn
r2[2] += scl

ERC()
