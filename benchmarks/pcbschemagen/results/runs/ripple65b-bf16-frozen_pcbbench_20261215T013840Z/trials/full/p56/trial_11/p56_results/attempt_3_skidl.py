from skidl import *

# ============================================================
# Nets
# ============================================================
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
miso  = Net("MISO")
cs    = Net("CS")
txp   = Net("TXP")
txn   = Net("TXN")
rxp   = Net("RXP")
rxn   = Net("RXN")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# W5500 Ethernet controller (LQFP-48)
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Differential Ethernet PHY pins ---
u1[1]  += txn                 # TXN
u1[2]  += txp                 # TXP
u1[5]  += rxn                 # RXN
u1[6]  += rxp                 # RXP

# --- Analog supply / ground ---
u1[3]  += gnd                 # AGND
u1[4]  += vdd                 # AVDD
u1[8]  += vdd                 # AVDD
u1[9]  += gnd                 # AGND
u1[11] += vdd                 # AVDD
u1[14] += gnd                 # AGND
u1[15] += vdd                 # AVDD
u1[16] += gnd                 # AGND
u1[17] += vdd                 # AVDD
u1[19] += gnd                 # AGND
u1[21] += vdd                 # AVDD
u1[48] += gnd                 # AGND

# --- Digital supply / ground ---
u1[28] += vdd                 # VDD
u1[29] += gnd                 # GND

# --- EXRES1: 10k to GND ---
r_exres = R_0805(value="10k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# --- VBG bypass: 10uF to GND ---
vbg_cap = C_0805(value="10uF")
u1[18] += vbg_cap[1]
vbg_cap[2] += gnd

# --- TOCAP: 4.7uF to GND ---
tocap = C_0805(value="4.7uF")
u1[20] += tocap[1]
tocap[2] += gnd

# --- 1V2O bypass: 10uF to GND ---
v12_cap = C_0805(value="10uF")
u1[22] += v12_cap[1]
v12_cap[2] += gnd

# --- RSTn: 10k pull-up to VDD ---
r_reset = R_0805(value="10k")
u1[37] += r_reset[1]
r_reset[2] += vdd

# --- PMODE[2:0] -> GND (MII mode) ---
u1[43] += gnd                 # PMODE2
u1[44] += gnd                 # PMODE1
u1[45] += gnd                 # PMODE0

# --- SPI interface ---
u1[32] += cs                  # SCSn (active low)
u1[33] += sclk                # SCLK
u1[34] += miso                # MISO
u1[35] += mosi                # MOSI

# --- DNC / NC / reserved / LED / clock pins ---
u1[7]  += NC                  # DNC
u1[12] += NC                  # NC
u1[13] += NC                  # NC
u1[23] += NC                  # RSVD
u1[24] += NC                  # SPDLED
u1[25] += NC                  # LINKLED
u1[26] += NC                  # DUPLED
u1[27] += NC                  # ACTLED
u1[30] += NC                  # XI/CLKIN (25 MHz clock - NC here)
u1[31] += NC                  # XO
u1[36] += NC                  # INTn
u1[38] += NC                  # RSVD
u1[39] += NC                  # RSVD
u1[40] += NC                  # RSVD
u1[41] += NC                  # RSVD
u1[42] += NC                  # RSVD
u1[46] += NC                  # NC
u1[47] += NC                  # NC

# ============================================================
# ESD protection: TPD4E05U06 (4-channel, low capacitance)
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

u2[1] += txp                  # D1+ -> TXP
u2[2] += txn                  # D1- -> TXN
u2[3] += gnd                  # GND
u2[4] += rxp                  # D2+ -> RXP
u2[5] += rxn                  # D2- -> RXN
u2[6] += NC                   # NC
u2[7] += NC                   # NC
u2[8] += gnd                  # GND
u2[9] += NC                   # NC
u2[10] += NC                  # NC

# ============================================================
# Decoupling capacitors: 100nF between VDD and GND
# ============================================================
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd
c_dec3[2] += gnd

ERC()
