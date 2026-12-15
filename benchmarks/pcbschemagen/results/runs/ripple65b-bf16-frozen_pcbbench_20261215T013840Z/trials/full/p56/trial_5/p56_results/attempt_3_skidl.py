from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
miso  = Net("MISO")
txp   = Net("TXP")
txn   = Net("TXN")
rxp   = Net("RXP")
rxn   = Net("RXN")

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Passives (instantiated BEFORE use)
# ------------------------------------------------------------------
r_cs    = R_0805(value="10k")     # CS pull-up
r_rst   = R_0805(value="10k")     # RSTn pull-up
r_exres = R_0805(value="12.4k")   # EXRES1 reference

c_tocap = C_0805(value="4.7uF")   # TOCAP
c_12v   = C_0805(value="10uF")    # 1V2O bypass

# ------------------------------------------------------------------
# W5500 Ethernet controller
# ------------------------------------------------------------------
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Differential Ethernet outputs (RMII) ---
u1[1] += txn          # TXN
u1[2] += txp          # TXP
u1[5] += rxn          # RXN
u1[6] += rxp          # RXP

# --- Analog / digital supplies and grounds ---
u1[3]  += gnd         # AGND
u1[4]  += vdd         # AVDD
u1[8]  += vdd         # AVDD
u1[9]  += gnd         # AGND
u1[11] += vdd         # AVDD
u1[14] += gnd         # AGND
u1[15] += vdd         # AVDD
u1[16] += gnd         # AGND
u1[17] += vdd         # AVDD
u1[19] += gnd         # AGND
u1[21] += vdd         # AVDD
u1[28] += vdd         # VDD
u1[29] += gnd         # GND
u1[48] += gnd         # AGND

# --- Special pins ---
u1[7]  += NC          # DNC
u1[10] += r_exres[1]  # EXRES1 -> 12.4k to GND
u1[12] += NC          # NC
u1[13] += NC          # NC
u1[18] += NC          # VBG
u1[20] += c_tocap[1]  # TOCAP -> 4.7uF to GND
u1[22] += c_12v[1]    # 1V2O -> 10uF bypass to GND
u1[23] += NC          # RSVD
u1[24] += NC          # SPDLED
u1[25] += NC          # LINKLED
u1[26] += NC          # DUPLED
u1[27] += NC          # ACTLED
u1[30] += NC          # XI/CLKIN (external 25MHz required)
u1[31] += NC          # XO
u1[36] += NC          # INTn
u1[38] += NC          # RSVD
u1[39] += NC          # RSVD
u1[40] += NC          # RSVD
u1[41] += NC          # RSVD
u1[42] += NC          # RSVD
u1[46] += NC          # NC
u1[47] += NC          # NC

# --- SPI interface ---
u1[32] += cs          # SCSn (active low)
u1[33] += sclk        # SCLK
u1[34] += miso        # MISO
u1[35] += mosi        # MOSI

# --- Reset ---
u1[37] += r_rst[1]    # RSTn -> 10k pull-up

# --- PHY mode configuration (RMII) ---
u1[43] += vdd         # PMODE2 = 1
u1[44] += gnd         # PMODE1 = 0
u1[45] += gnd         # PMODE0 = 0

# ------------------------------------------------------------------
# ESD protection (TPD4E05U06)
# ------------------------------------------------------------------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# TX pair protection (in series between W5500 and cable)
u2[1] += txp          # D1+ -> TXP
u2[2] += txn          # D1- -> TXN
# RX pair protection (in series between W5500 and cable)
u2[4] += rxp          # D2+ -> RXP
u2[5] += rxn          # D2- -> RXN

# Grounds
u2[3] += gnd          # GND
u2[8] += gnd          # GND
# NC pins
u2[6]  += NC          # NC
u2[7]  += NC          # NC
u2[9]  += NC          # NC
u2[10] += NC          # NC

# ------------------------------------------------------------------
# Pull-up / configuration resistors
# ------------------------------------------------------------------
vdd += r_cs[1]
cs  += r_cs[2]

vdd += r_rst[1]
u1[37] += r_rst[2]

u1[10] += r_exres[1]
r_exres[2] += gnd

# ------------------------------------------------------------------
# Decoupling capacitors: 100nF on every AVDD/VDD pin of W5500
# ------------------------------------------------------------------
decoupling_pins = [4, 8, 11, 15, 17, 21, 28]

for pin in decoupling_pins:
    c = C_0805(value="100nF")
    u1[pin] += c[1]
    c[2] += gnd

# ------------------------------------------------------------------
# Special capacitors: TOCAP (4.7uF) and 1V2O bypass (10uF)
# ------------------------------------------------------------------
u1[20] += c_tocap[1]
c_tocap[2] += gnd

u1[22] += c_12v[1]
c_12v[2] += gnd

ERC()
