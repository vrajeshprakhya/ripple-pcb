from skidl import *

# ===================== Nets =====================
vbus   = Net("VBUS")     # 5 V USB bus input
usb_dp = Net("D+")       # USB differential data +
usb_dm = Net("D-")       # USB differential data -
gnd    = Net("GND")      # Ground
txd    = Net("TXD")      # UART TX output (3.3 V)
rxd    = Net("RXD")      # UART RX input  (3.3 V)
vdd    = Net("VDD")      # 3.3 V from CP2102N internal LDO

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== Reset pull-up =====================
r_rst = R_0805(value="10k")
vdd   += r_rst[1]
r_rst[2] += Net("RSTB")   # temporary net, connected to u1 pin 9 below

# ===================== CP2102N =====================
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[4]  += usb_dp          # D+
u1[5]  += usb_dm          # D-
u1[6]  += vdd             # VDD (3.3 V internal LDO output)
u1[7]  += vbus            # VREGIN (5 V input)
u1[8]  += vbus            # VBUS sense
u1[3]  += gnd             # GND
u1[29] += gnd             # EP (exposed pad)
u1[25] += rxd             # RXD
u1[26] += txd             # TXD
u1[9]  += r_rst[2]        # RSTb pulled up to VDD

# Unused pins -> NC
for p in [1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
          20, 21, 22, 23, 24, 27, 28]:
    u1[p] += NC

# ===================== TPD4E05U06 ESD =====================
tpd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd1[1] += usb_dp         # D1+ -> USB D+
tpd1[2] += usb_dm         # D1- -> USB D-
tpd1[3] += gnd            # GND
tpd1[8] += gnd            # GND
tpd1[4] += NC             # D2+ unused
tpd1[5] += NC             # D2- unused
tpd1[6] += NC
tpd1[7] += NC
tpd1[9] += NC
tpd1[10] += NC

# ===================== Decoupling =====================
# 100 nF on VDD (pin 6) to GND
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

# 100 nF on VREGIN (pin 7, 5 V rail) to GND
c_vreg = C_0805(value="100nF")
c_vreg[1] += vbus
c_vreg[2] += gnd

ERC()
