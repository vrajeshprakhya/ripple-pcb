from skidl import *

# ============================================================
# Nets
# ============================================================
vdd    = Net("VDD")
gnd    = Net("GND")

sclk   = Net("SCLK")
mosi   = Net("MOSI")
cs     = Net("CS")
miso   = Net("MISO")

txp    = Net("TXP")
txn    = Net("TXN")
rxp    = Net("RXP")
rxn    = Net("RXN")

# Nets representing the far side of the magnetics (RJ45 pins)
rj45_txp = Net("RJ45_TXP")   # RJ45 pin 1
rj45_txn = Net("RJ45_TXN")   # RJ45 pin 2
rj45_rxp = Net("RJ45_RXP")   # RJ45 pin 3
rj45_rxn = Net("RJ45_RXN")   # RJ45 pin 6

xtal   = Net("XTAL")         # 25 MHz crystal

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# W5500 Ethernet controller
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Power: AVDD (analog 3.3V) ---
u1[4]  += vdd   # AVDD
u1[8]  += vdd   # AVDD
u1[11] += vdd   # AVDD
u1[15] += vdd   # AVDD
u1[17] += vdd   # AVDD
u1[21] += vdd   # AVDD

# --- Power: VDD (digital 3.3V) ---
u1[28] += vdd   # VDD

# --- Ground: AGND ---
u1[3]  += gnd   # AGND
u1[9]  += gnd   # AGND
u1[14] += gnd   # AGND
u1[16] += gnd   # AGND
u1[19] += gnd   # AGND
u1[48] += gnd   # AGND

# --- Ground: GND ---
u1[29] += gnd   # GND

# --- Ethernet differential pairs ---
u1[1] += txn    # TXN
u1[2] += txp    # TXP
u1[5] += rxn    # RXN
u1[6] += rxp    # RXP

# --- SPI interface ---
u1[32] += cs    # SCSn (active low)
u1[33] += sclk  # SCLK
u1[34] += miso  # MISO
u1[35] += mosi  # MOSI

# --- EXRES1: 12.4k to GND ---
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# --- TOCAP: 4.7uF to GND ---
c_tocap = C_0805(value="4.7uF")
u1[20] += c_tocap[1]
c_tocap[2] += gnd

# --- 1V2O: 10uF bypass to GND ---
c_1v2o = C_0805(value="10uF")
u1[22] += c_1v2o[1]
c_1v2o[2] += gnd

# --- Crystal oscillator (25 MHz) ---
u1[30] += xtal  # XI/CLKIN
u1[31] += xtal  # XO

# --- PHY mode pins: auto-negotiation (tied low) ---
u1[43] += gnd   # PMODE2
u1[44] += gnd   # PMODE1
u1[45] += gnd   # PMODE0

# --- Reset: release to VDD ---
u1[37] += vdd   # RSTn

# --- Unused / reserved pins marked NC ---
u1[7]  += NC    # DNC
u1[12] += NC    # NC
u1[13] += NC    # NC
u1[18] += NC    # VBG
u1[23] += NC    # RSVD
u1[24] += NC    # SPDLED
u1[25] += NC    # LINKLED
u1[26] += NC    # DUPLED
u1[27] += NC    # ACTLED
u1[36] += NC    # INTn
u1[38] += NC    # RSVD
u1[39] += NC    # RSVD
u1[40] += NC    # RSVD
u1[41] += NC    # RSVD
u1[42] += NC    # RSVD
u1[46] += NC    # NC
u1[47] += NC    # NC

# ============================================================
# Decoupling capacitors: one 100nF per supply pin
# ============================================================
c_avdd1 = C_0805(value="100nF"); c_avdd1[1] += vdd; c_avdd1[2] += gnd   # pin 4
c_avdd2 = C_0805(value="100nF"); c_avdd2[1] += vdd; c_avdd2[2] += gnd   # pin 8
c_avdd3 = C_0805(value="100nF"); c_avdd3[1] += vdd; c_avdd3[2] += gnd   # pin 11
c_avdd4 = C_0805(value="100nF"); c_avdd4[1] += vdd; c_avdd4[2] += gnd   # pin 15
c_avdd5 = C_0805(value="100nF"); c_avdd5[1] += vdd; c_avdd5[2] += gnd   # pin 17
c_avdd6 = C_0805(value="100nF"); c_avdd6[1] += vdd; c_avdd6[2] += gnd   # pin 21
c_vdd   = C_0805(value="100nF"); c_vdd[1]   += vdd; c_vdd[2]   += gnd   # pin 28

# ============================================================
# ESD protection (TPD4E05U06)
#   D1+ / D1-  -> TX pair
#   D2+ / D2-  -> RX pair
# ============================================================
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# ESD ground pins
esd1[3] += gnd   # GND
esd1[8] += gnd   # GND

# TX pair through ESD channel 1
u1[2] += esd1[1]   # TXP -> D1+
u1[1] += esd1[2]   # TXN -> D1-

# RX pair through ESD channel 2
u1[6] += esd1[4]   # RXP -> D2+
u1[5] += esd1[5]   # RXN -> D2-

# Unused ESD pins
esd1[6]  += NC     # NC
esd1[7]  += NC     # NC
esd1[9]  += NC     # NC
esd1[10] += NC     # NC

# ============================================================
# RJ45 magnetic interface (modeled with 4 inductors + 50R CT terms)
# ============================================================
# TX path: ESD -> magnetics -> RJ45
l_txp = L_0805(value="100uH")
esd1[1] += l_txp[1]      # D1+ -> TX transformer primary
l_txp[2] += rj45_txp     # -> RJ45 pin 1

l_txn = L_0805(value="100uH")
esd1[2] += l_txn[1]      # D1- -> TX transformer primary
l_txn[2] += rj45_txn     # -> RJ45 pin 2

# RX path: RJ45 -> magnetics -> ESD -> W5500
l_rxp = L_0805(value="100uH")
rj45_rxp += l_rxp[1]     # RJ45 pin 3 -> RX transformer secondary
l_rxp[2] += esd1[4]      # -> D2+

l_rxn = L_0805(value="100uH")
rj45_rxn += l_rxn[1]     # RJ45 pin 6 -> RX transformer secondary
l_rxn[2] += esd1[5]      # -> D2-

# Center-tap termination resistors: 50R to VDD
r_txp_ct = R_0805(value="50")
r_txp_ct[1] += rj45_txp
r_txp_ct[2] += vdd

r_txn_ct = R_0805(value="50")
r_txn_ct[1] += rj45_txn
r_txn_ct[2] += vdd

r_rxp_ct = R_0805(value="50")
r_rxp_ct[1] += rj45_rxp
r_rxp_ct[2] += vdd

r_rxn_ct = R_0805(value="50")
r_rxn_ct[1] += rj45_rxn
r_rxn_ct[2] += vdd

ERC()
