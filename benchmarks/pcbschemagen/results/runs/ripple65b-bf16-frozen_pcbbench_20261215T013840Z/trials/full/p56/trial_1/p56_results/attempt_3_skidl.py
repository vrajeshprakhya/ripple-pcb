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
clk    = Net("CLK")
rstn   = Net("RSTN")
intn   = Net("INTN")
vbg    = Net("VBG")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# W5500 Ethernet controller (LQFP-48)
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Ethernet differential pairs ---
u1[2] += txp        # TXP output
u1[1] += txn        # TXN output
u1[6] += rxp        # RXP input
u1[5] += rxn        # RXN input

# --- Analog supply (AVDD) ---
u1[4]  += vdd
u1[8]  += vdd
u1[11] += vdd
u1[15] += vdd
u1[17] += vdd
u1[21] += vdd

# --- Analog ground (AGND) ---
u1[3]  += gnd
u1[9]  += gnd
u1[14] += gnd
u1[16] += gnd
u1[19] += gnd
u1[48] += gnd

# --- Digital supply / ground ---
u1[28] += vdd
u1[29] += gnd

# --- SPI interface ---
u1[33] += sclk
u1[34] += miso
u1[35] += mosi
u1[32] += cs

# --- Clock input (25 MHz) ---
u1[30] += clk

# --- Reset / Interrupt ---
u1[37] += rstn
u1[36] += intn

# --- EXRES1 : 12.4k to GND ---
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# --- TOCAP : 4.7uF to GND ---
c_tocap = C_0805(value="4.7uF")
u1[20] += c_tocap[1]
c_tocap[2] += gnd

# --- 1V2O : 10uF bypass to GND ---
c_12v = C_0805(value="10uF")
u1[22] += c_12v[1]
c_12v[2] += gnd

# --- VBG output ---
u1[18] += vbg

# --- PMODE pins : GND for standard 10/100 operation ---
u1[43] += gnd       # PMODE2
u1[44] += gnd       # PMODE1
u1[45] += gnd       # PMODE0

# --- RSTn pull-up ---
r_rst = R_0805(value="10k")
u1[37] += r_rst[1]
r_rst[2] += vdd

# --- Decoupling: 100nF on each supply cluster ---
c_vdd1 = C_0805(value="100nF")
u1[28] += c_vdd1[1]
c_vdd1[2] += gnd

c_vdd2 = C_0805(value="100nF")
u1[4] += c_vdd2[1]
c_vdd2[2] += gnd

c_vdd3 = C_0805(value="100nF")
u1[11] += c_vdd3[1]
c_vdd3[2] += gnd

c_vdd4 = C_0805(value="100nF")
u1[21] += c_vdd4[1]
c_vdd4[2] += gnd

# --- Bulk decoupling on digital VDD ---
c_bulk = C_0805(value="10uF")
u1[28] += c_bulk[1]
c_bulk[2] += gnd

# --- Unused / reserved pins ---
u1[7]  += NC        # DNC
u1[12] += NC
u1[13] += NC
u1[23] += NC        # RSVD
u1[24] += NC        # SPDLED
u1[25] += NC        # LINKLED
u1[26] += NC        # DUPLED
u1[27] += NC        # ACTLED
u1[31] += NC        # XO
u1[38] += NC        # RSVD
u1[39] += NC        # RSVD
u1[40] += NC        # RSVD
u1[41] += NC        # RSVD
u1[42] += NC        # RSVD
u1[46] += NC
u1[47] += NC

# ============================================================
# TPD4E05U06 4-channel ESD protection (SOT-553)
#   Channel 1 (D1+/D1-) protects TX pair
#   Channel 2 (D2+/D2-) protects RX pair
# ============================================================
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# TX pair protection
u1[2] += esd1[1]    # W5500 TXP -> D1+
u1[1] += esd1[2]    # W5500 TXN -> D1-
esd1[1] += txp      # to magnetics / RJ45
esd1[2] += txn      # to magnetics / RJ45

# RX pair protection
u1[6] += esd1[4]    # W5500 RXP -> D2+
u1[5] += esd1[5]    # W5500 RXN -> D2-
esd1[4] += rxp      # from magnetics / RJ45
esd1[5] += rxn      # from magnetics / RJ45

# ESD ground pins
esd1[3] += gnd
esd1[8] += gnd

# ESD NC pins
esd1[6]  += NC
esd1[7]  += NC
esd1[9]  += NC
esd1[10] += NC

ERC()
