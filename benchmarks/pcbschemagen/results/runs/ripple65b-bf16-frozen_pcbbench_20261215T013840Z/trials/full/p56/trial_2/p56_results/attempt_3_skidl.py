from skidl import *

# ============================================================
# Nets
# ============================================================
VDD   = Net("VDD")      # 3.3V supply
GND   = Net("GND")      # Ground

# SPI interface (from host MCU)
SCLK  = Net("SCLK")
MOSI  = Net("MOSI")
CS    = Net("CS")
MISO  = Net("MISO")

# Ethernet differential pairs (to RJ45 magnetics)
TXP   = Net("TXP")
TXN   = Net("TXN")
RXP   = Net("RXP")
RXN   = Net("RXN")

# ============================================================
# W5500 Ethernet controller
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# --- Power: AVDD (pins 4,8,11,15,17,21) and VDD (pin 28) ---
u1[4]  += VDD   # AVDD
u1[8]  += VDD   # AVDD
u1[11] += VDD   # AVDD
u1[15] += VDD   # AVDD
u1[17] += VDD   # AVDD
u1[21] += VDD   # AVDD
u1[28] += VDD   # VDD

# --- Ground: AGND (3,9,14,16,19,48) and GND (29) ---
u1[3]  += GND   # AGND
u1[9]  += GND   # AGND
u1[14] += GND   # AGND
u1[16] += GND   # AGND
u1[19] += GND   # AGND
u1[29] += GND   # GND
u1[48] += GND   # AGND

# --- Ethernet differential pairs ---
u1[1] += TXN    # TXN output
u1[2] += TXP    # TXP output
u1[5] += RXN    # RXN input
u1[6] += RXP    # RXP input

# --- SPI interface ---
u1[32] += CS    # SCSn (active low)
u1[33] += SCLK  # SCLK
u1[34] += MISO  # MISO (output from W5500)
u1[35] += MOSI  # MOSI (input to W5500)

# --- Reset with pull-up ---
u1[37] += RSTn_net  # placeholder, defined below via resistor

# --- PHY configuration pins: 100BaseTX full-duplex ---
# PMODE2=0, PMODE1=1, PMODE0=1
u1[43] += GND   # PMODE2 = 0
u1[44] += VDD   # PMODE1 = 1
u1[45] += VDD   # PMODE0 = 1

# --- EXRES1: 12.4k to GND ---
u1[10] += EXRES1_net

# --- TOCAP: 4.7uF to GND ---
u1[20] += TOCAP_net

# --- 1V2O: bypass with 10uF to GND ---
u1[22] += VDD12_net

# --- VBG: bandgap output, 100nF to GND ---
u1[18] += VBG_net

# --- Unused / NC pins ---
u1[7]  += NC    # DNC
u1[12] += NC    # NC
u1[13] += NC    # NC
u1[23] += NC    # RSVD
u1[24] += NC    # SPDLED
u1[25] += NC    # LINKLED
u1[26] += NC    # DUPLED
u1[27] += NC    # ACTLED
u1[30] += NC    # XI/CLKIN (external 25 MHz clock not used; XO driven externally)
u1[31] += NC    # XO
u1[36] += NC    # INTn (unused in this design)
u1[38] += NC    # RSVD
u1[39] += NC    # RSVD
u1[40] += NC    # RSVD
u1[41] += NC    # RSVD
u1[42] += NC    # RSVD
u1[46] += NC    # NC
u1[47] += NC    # NC

# ============================================================
# Templates for passives
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Reset pull-up: 10k from RSTn to VDD ---
RSTn_net = Net("RSTn")
r_rst = R_0805(value="10k")
vdd    += r_rst[1]
r_rst[2] += u1[37]

# --- SPI CS pull-up: 10k from CS to VDD ---
r_cs = R_0805(value="10k")
vdd  += r_cs[1]
r_cs[2] += u1[32]

# --- EXRES1: 12.4k from pin 10 to GND ---
EXRES1_net = Net("EXRES1")
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += GND

# --- TOCAP: 4.7uF from pin 20 to GND ---
TOCAP_net = Net("TOCAP")
c_tocap = C_0805(value="4.7uF")
u1[20] += c_tocap[1]
c_tocap[2] += GND

# --- 1V2O bypass: 10uF from pin 22 to GND ---
VDD12_net = Net("VDD12")
c_1v2o = C_0805(value="10uF")
u1[22] += c_1v2o[1]
c_1v2o[2] += GND

# --- VBG: 100nF from pin 18 to GND ---
VBG_net = Net("VBG")
c_vbg = C_0805(value="100nF")
u1[18] += c_vbg[1]
c_vbg[2] += GND

# ============================================================
# Decoupling: >= 8 capacitors on VDD rail
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += VDD
    c[2] += GND

# Bulk decoupling capacitor
c_bulk = C_0805(value="10uF")
c_bulk[1] += VDD
c_bulk[2] += GND

# ============================================================
# ERC
# ============================================================
ERC()
