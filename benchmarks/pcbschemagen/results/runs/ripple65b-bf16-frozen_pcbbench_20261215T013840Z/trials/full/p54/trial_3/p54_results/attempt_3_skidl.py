from skidl import *

# ---------- Nets ----------
vbus      = Net("VBUS")
dp        = Net("D+")
dm        = Net("D-")
gnd       = Net("GND")
bat_chg   = Net("BAT_CHG")
bat       = Net("BAT")
sys_net   = Net("SYS")
vdd_3v3   = Net("VDD_3V3")
sda       = Net("SDA")
scl       = Net("SCL")
sw        = Net("SW")
reg_n     = Net("REGN")
pmid      = Net("PMID")
ce        = Net("CE")
qon       = Net("QON")
stat      = Net("STAT")
int_n     = Net("INT")
d_sel     = Net("DSEL")
ilim      = Net("ILIM")
ts        = Net("TS")
otg       = Net("OTG")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_1212 = Part("test", "C", TEMPLATE, footprint="test:C_1212")

# ---------- USB ESD protection ----------
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1]  += dp      # D1+
esd1[2]  += dm      # D1-
esd1[3]  += gnd     # GND
esd1[4]  += NC      # D2+
esd1[5]  += NC      # D2-
esd1[6]  += NC      # NC
esd1[7]  += NC      # NC
esd1[8]  += gnd     # GND
esd1[9]  += NC      # NC
esd1[10] += NC      # NC

# ---------- 3.3V LDO ----------
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[1] += gnd       # ADJ/GND  (fixed 3.3V mode)
ldo[2] += vdd_3v3   # OUTPUT_1
ldo[3] += vbus      # INPUT
ldo[4] += NC        # OUTPUT_2 (unused)

# ---------- BQ25895 charger ----------
chg = Part("test", "BQ25895", footprint="test:BQ25895")
chg[1]  += vbus     # VBUS
chg[2]  += dp       # D+
chg[3]  += dm       # D-
chg[4]  += stat     # STAT (open-drain status out)
chg[5]  += scl      # SCL
chg[6]  += sda      # SDA
chg[7]  += int_n    # INT (open-drain interrupt out)
chg[8]  += otg      # OTG (boost mode enable)
chg[9]  += ce       # CE  (active-low charge enable)
chg[10] += ilim     # ILIM (input current limit set)
chg[11] += ts       # TS  (battery temp sense / NTC)
chg[12] += qon      # QON (BATFET control, active-low)
chg[13] += bat_chg  # BAT
chg[14] += bat_chg  # BAT
chg[15] += sys_net  # SYS
chg[16] += sys_net  # SYS
chg[17] += gnd      # PGND
chg[18] += gnd      # PGND
chg[19] += sw       # SW
chg[20] += sw       # SW
chg[21] += sw       # BTST (bootstrap cap to SW)
chg[22] += reg_n    # REGN (internal LDO out)
chg[23] += pmid     # PMID (power path out)
chg[24] += d_sel    # DSEL (D+/D- detection enable)
chg[25] += gnd      # PGND (exposed pad)

# ---------- INA226 monitor ----------
mon = Part("test", "INA226", footprint="test:INA226")
mon[1] += gnd            # A1 (addr -> GND)
mon[2] += gnd            # A0 (addr -> GND)
mon[3] += sda            # SDA
mon[4] += scl            # SCL
mon[5] += vdd_3v3        # VS
mon[6] += gnd            # GND
mon[7] += bat            # VIN- (shunt load side)
mon[8] += bat_chg        # VIN+ (shunt supply side)

# ---------- I2C pull-ups (4.7k) ----------
r_sda = R_0805(value="4.7k")
r_scl = R_0805(value="4.7k")
vdd_3v3 += r_sda[1], r_scl[1]
sda     += r_sda[2]
scl     += r_scl[2]

# ---------- Enable pull-ups (10k, active-low outputs) ----------
r_ce  = R_0805(value="10k")
r_qon = R_0805(value="10k")
vdd_3v3 += r_ce[1], r_qon[1]
ce      += r_ce[2]
qon     += r_qon[2]

# ---------- STAT / INT pull-ups (open-drain outputs) ----------
r_stat = R_0805(value="10k")
r_int  = R_0805(value="10k")
vdd_3v3 += r_stat[1], r_int[1]
stat    += r_stat[2]
int_n   += r_int[2]

# ---------- Current-sense shunt (0.1 ohm) ----------
r_shunt = R_0805(value="0.1")
r_shunt[1] += bat_chg
r_shunt[2] += bat

# ---------- Decoupling / bulk capacitors ----------
# VBUS
c_vbus1 = C_0805(value="100nF"); c_vbus1[1] += vbus;   c_vbus1[2] += gnd
c_vbus2 = C_0805(value="100nF"); c_vbus2[1] += vbus;   c_vbus2[2] += gnd
c_vbus3 = C_1212(value="10uF");  c_vbus3[1] += vbus;   c_vbus3[2] += gnd

# 3.3V rail
c_33_1 = C_0805(value="100nF"); c_33_1[1] += vdd_3v3; c_33_1[2] += gnd
c_33_2 = C_0805(value="100nF"); c_33_2[1] += vdd_3v3; c_33_2[2] += gnd
c_33_3 = C_1212(value="10uF");  c_33_3[1] += vdd_3v3; c_33_3[2] += gnd

# BAT rail
c_bat1 = C_0805(value="100nF"); c_bat1[1] += bat;  c_bat1[2] += gnd
c_bat2 = C_1212(value="10uF");  c_bat2[1] += bat;  c_bat2[2] += gnd

# SYS rail
c_sys1 = C_0805(value="100nF"); c_sys1[1] += sys_net; c_sys1[2] += gnd
c_sys2 = C_1212(value="10uF");  c_sys2[1] += sys_net; c_sys2[2] += gnd

# REGN bypass (internal LDO)
c_regn = C_0805(value="1uF"); c_regn[1] += reg_n; c_regn[2] += gnd

# PMID bypass
c_pmid = C_0805(value="1uF"); c_pmid[1] += pmid; c_pmid[2] += gnd

# Bootstrap capacitor (BTST -> SW)
c_bst = C_0805(value="100nF"); c_bst[1] += chg[21]; c_bst[2] += sw

ERC()
