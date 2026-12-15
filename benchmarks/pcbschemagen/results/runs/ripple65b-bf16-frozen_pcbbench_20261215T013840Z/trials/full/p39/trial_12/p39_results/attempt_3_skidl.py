from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS")        # 5 V USB bus input
usb_dp  = Net("USB_DP")      # USB D+ from connector (ESD-protected side)
usb_dm  = Net("USB_DM")      # USB D- from connector (ESD-protected side)
gnd     = Net("GND")
txd     = Net("TXD")         # UART TX output
rxd     = Net("RXD")         # UART RX output
vdd_33  = Net("VDD_33")      # 3.3 V output (CP2102N internal LDO)
rstb    = Net("RSTB")        # Reset (active low) with pull-up
xtal    = Net("XTAL")        # Crystal oscillator net

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# USB ESD protection: TPD4E05U06
#   D1+/D1-  -> USB D+ / D-
#   GND pins 3 & 8 -> GND
#   D2+/D2- and NC pins left unconnected
# ============================================================
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[1] += usb_dp        # D1+  protects USB D+
tpd[2] += usb_dm        # D1-  protects USB D-
tpd[3] += gnd           # GND
tpd[8] += gnd           # GND
tpd[4,5,6,7,9,10] += NC # D2+, D2-, NC, NC, NC, NC

# ============================================================
# Decoupling capacitors (100 nF on every supply pin pair)
# ============================================================
c_vdd  = C_0805(value="100nF")   # CP2102N VDD <-> GND
c_vdd[1] += vdd_33
c_vdd[2] += gnd

c_vbus = C_0805(value="100nF")   # CP2102N VREGIN (VBUS) <-> GND
c_vbus[1] += vbus
c_vbus[2] += gnd

# ============================================================
# Reset pull-up (10 k to VDD)
# ============================================================
r_rst = R_0805(value="10k")
r_rst[1] += vdd_33
r_rst[2] += rstb

# ============================================================
# Crystal oscillator: 24 MHz + 20 pF load caps
# ============================================================
xtal_part = Part("test", "CRYSTAL", value="24MHz", footprint="test:CRYSTAL")
xtal_part[1] += xtal
xtal_part[2] += xtal

c_load1 = C_0805(value="20pF")
c_load1[1] += xtal
c_load1[2] += gnd

c_load2 = C_0805(value="20pF")
c_load2[1] += xtal
c_load2[2] += gnd

# ============================================================
# CP2102N USB-to-UART bridge
# ============================================================
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[3]  += gnd       # GND
u1[6]  += vdd_33    # VDD (3.3 V from internal LDO) -> output rail
u1[7]  += vbus      # VREGIN (5 V input)
u1[8]  += vbus      # VBUS sense (5 V)
u1[29] += gnd       # EP (exposed pad)
u1[4]  += tpd[1]    # D+  (after ESD)
u1[5]  += tpd[2]    # D-  (after ESD)
u1[25] += rxd       # RXD output node
u1[26] += txd       # TXD output node
u1[9]  += rstb      # RSTb (active low, pulled up)

# Unused / no-connect pins on CP2102N
u1[1,2,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,27,28] += NC

ERC()
