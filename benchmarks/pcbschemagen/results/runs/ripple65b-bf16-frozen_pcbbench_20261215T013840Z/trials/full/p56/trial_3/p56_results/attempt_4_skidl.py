from skidl import *

# ============================================================
# Nets
# ============================================================
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs   = Net("CS")
miso = Net("MISO")

# Ethernet differential pairs (to RJ45 magnetics)
txp = Net("TXP")
txn = Net("TXN")
rxp = Net("RXP")
rxn = Net("RXN")

# ============================================================
# W5500 Ethernet controller
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Power ---
u1[4]  += vdd   # AVDD
u1[8]  += vdd   # AVDD
u1[11] += vdd   # AVDD
u1[15] += vdd   # AVDD
u1[17] += vdd   # AVDD
u1[21] += vdd   # AVDD
u1[28] += vdd   # VDD (digital)
u1[3]  += gnd   # AGND
u1[9]  += gnd   # AGND
u1[14] += gnd   # AGND
u1[16] += gnd   # AGND
u1[19] += gnd   # AGND
u1[29] += gnd   # GND (digital)
u1[48] += gnd   # AGND

# --- Ethernet differential pairs ---
u1[2] += txp    # TXP
u1[1] += txn    # TXN
u1[6] += rxp    # RXP
u1[5] += rxn    # RXN

# --- SPI interface ---
u1[33] += sclk  # SCLK
u1[35] += mosi  # MOSI
u1[32] += cs    # SCSn (chip select)
u1[34] += miso  # MISO

# --- Crystal (25 MHz) ---
c_osc1 = Part("test", "C", value="10uF", footprint="test:C_0805")
c_osc2 = Part("test", "C", value="10uF", footprint="test:C_0805")
u1[30] += c_osc1[1]; c_osc1[2] += gnd   # XI/CLKIN
u1[31] += c_osc2[1]; c_osc2[2] += gnd   # XO

# --- EXRES1: 12.4k to GND ---
r_exres = Part("test", "R", value="12k", footprint="test:R_0805")
u1[10] += r_exres[1]
r_exres[2] += gnd

# --- TOCAP: 4.7uF to GND ---
c_tocap = Part("test", "C", value="4.7uF", footprint="test:C_0805")
u1[20] += c_tocap[1]
c_tocap[2] += gnd

# --- 1V2O: 10uF bypass to GND ---
c_1v2o = Part("test", "C", value="10uF", footprint="test:C_0805")
u1[22] += c_1v2o[1]
c_1v2o[2] += gnd

# --- VBG: 100nF to GND ---
c_vbg = Part("test", "C", value="100nF", footprint="test:C_0805")
u1[18] += c_vbg[1]
c_vbg[2] += gnd

# --- Reset: 10k pull-up ---
r_rst = Part("test", "R", value="10k", footprint="test:R_0805")
u1[37] += r_rst[1]
r_rst[2] += vdd

# --- CS pull-up (10k) ---
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
u1[32] += r_cs[1]
r_cs[2] += vdd

# --- PHY mode pins: tie to GND (default mode) ---
u1[43] += gnd   # PMODE2
u1[44] += gnd   # PMODE1
u1[45] += gnd   # PMODE0

# --- LED pins: 10k pull-ups to VDD ---
r_led_act = Part("test", "R", value="10k", footprint="test:R_0805")
u1[27] += r_led_act[1]; r_led_act[2] += vdd   # ACTLED
r_led_lnk = Part("test", "R", value="10k", footprint="test:R_0805")
u1[25] += r_led_lnk[1]; r_led_lnk[2] += vdd   # LINKLED
r_led_spd = Part("test", "R", value="10k", footprint="test:R_0805")
u1[24] += r_led_spd[1]; r_led_spd[2] += vdd   # SPDLED
r_led_dup = Part("test", "R", value="10k", footprint="test:R_0805")
u1[26] += r_led_dup[1]; r_led_dup[2] += vdd   # DUPLED

# --- Interrupt: 10k pull-up ---
r_int = Part("test", "R", value="10k", footprint="test:R_0805")
u1[36] += r_int[1]
r_int[2] += vdd

# --- NC pins (only pins that exist on W5500) ---
u1[7]  += NC
u1[12] += NC
u1[13] += NC
u1[23] += NC
u1[38] += NC
u1[39] += NC
u1[40] += NC
u1[41] += NC
u1[42] += NC
u1[46] += NC
u1[47] += NC

# ============================================================
# ESD protection (TPD4E05U06) on Ethernet differential pairs
# ============================================================
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[3]  += gnd
esd[8]  += gnd
esd[1]  += u1[2]   # D1+ -> TXP
esd[2]  += u1[1]   # D1- -> TXN
esd[4]  += u1[6]   # D2+ -> RXP
esd[5]  += u1[5]   # D2- -> RXN
esd[6]  += NC
esd[7]  += NC
esd[9]  += NC
esd[10] += NC

# ============================================================
# Decoupling: 100nF on every VDD/AVDD pin group + bulk
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Local 100nF decoupling (4 caps covering AVDD group and VDD/GND)
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# Bulk capacitance on 3.3V rail
c_bulk = Part("test", "C", value="10uF", footprint="test:C_0805")
c_bulk[1] += vdd
c_bulk[2] += gnd

ERC()
