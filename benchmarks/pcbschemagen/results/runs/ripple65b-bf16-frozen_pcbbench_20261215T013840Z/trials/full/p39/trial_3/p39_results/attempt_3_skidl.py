from skidl import *

# ============================================================
#  USB-to-UART Bridge : CP2102N + TPD4E05U06 ESD Protection
# ============================================================

# ------------------------- Nets -----------------------------
vbus   = Net("VBUS")      # 5 V USB bus input
usb_dp = Net("D+")        # USB data positive
usb_dm = Net("D-")        # USB data negative
gnd    = Net("GND")       # Common ground
txd    = Net("TXD")       # UART transmit (3.3 V output)
rxd    = Net("RXD")       # UART receive (3.3 V input)
vdd33  = Net("VDD33")     # 3.3 V rail (CP2102N internal LDO output)

# ------------------------ Templates -------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------- Passives first -------------------------
# Reset pull-up (10k to VDD)
r1 = R_0805(value="10k")

# Decoupling capacitors
c1 = C_0805(value="100nF")   # HF decoupling on 3.3 V
c2 = C_0805(value="10uF")    # Bulk on 3.3 V
c3 = C_0805(value="100nF")   # HF decoupling on VREGIN (5 V)

# ------------------- CP2102N USB-UART bridge ---------------
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[3]  += gnd             # GND
u1[4]  += usb_dp          # D+  (through ESD array)
u1[5]  += usb_dm          # D-  (through ESD array)
u1[6]  += vdd33           # VDD  (3.3 V regulated output / I/O supply)
u1[7]  += vbus            # VREGIN (5 V input to internal LDO)
u1[8]  += vbus            # VBUS sense (5 V)
u1[9]  += r1[2]           # RSTb (active low) -> 10k pull-up
u1[25] += rxd             # RXD input
u1[26] += txd             # TXD output
u1[29] += gnd             # EP (exposed pad) -> GND

# Unused CP2102N pins -> NC
for p in [1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18,
          19, 20, 21, 22, 23, 24, 27, 28]:
    u1[p] += NC

# ---------------- Reset pull-up wiring ----------------------
r1[1] += vdd33
r1[2] += u1[9]

# ------------------- Decoupling wiring ----------------------
# 100 nF HF decoupling on 3.3 V rail (mandatory per IC)
c1[1] += vdd33
c1[2] += gnd

# 10 uF bulk on 3.3 V rail
c2[1] += vdd33
c2[2] += gnd

# 100 nF on VREGIN (5 V) for the internal LDO
c3[1] += vbus
c3[2] += gnd

# ---------------- USB ESD protection (TPD4E05U06) ---------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += usb_dp           # D1+ protected data line
u2[2] += usb_dm           # D1- protected data line
u2[3] += gnd              # GND
u2[8] += gnd              # GND
# Unused second channel and NC pins -> NC
u2[4]  += NC              # D2+ (unused channel)
u2[5]  += NC              # D2- (unused channel)
u2[6]  += NC              # NC
u2[7]  += NC              # NC
u2[9]  += NC              # NC
u2[10] += NC              # NC

ERC()
