from skidl import *

# ============================================================
# Nets
# ============================================================
vdd      = Net("VDD")        # Primary 3.3 V supply
gnd      = Net("GND")        # Primary ground
tx_d     = Net("TXD")        # Primary TXD input
rx_d     = Net("RXD")        # Primary RXD output
can_h    = Net("CANH")       # CAN high bus output
can_l    = Net("CANL")       # CAN low bus output
iso_vdd  = Net("ISO_VDD")    # Isolated 3.3 V (secondary)
iso_gnd  = Net("ISO_GND")    # Isolated ground (secondary)
iso_tx_d = Net("ISO_TXD")    # Isolated TXD (to transceiver D)
iso_rx_d = Net("ISO_RXD")    # Isolated RXD (from transceiver R)
iso_vref = Net("ISO_VREF")   # SN65HVD230 VREF

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# ISO7741 - 6-channel digital isolator (data path)
# ============================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd        # Vcc1  (primary supply)
u1[2]  += tx_d       # INA   <- primary TXD
u1[3]  += iso_rx_d   # INB   <- isolated RXD from transceiver
u1[4]  += NC         # INC   (unused)
u1[5]  += NC         # IND   (unused)
u1[6]  += NC         # INE   (unused)
u1[7]  += NC         # INF   (unused)
u1[8]  += gnd        # GND1  (primary ground)
u1[9]  += iso_gnd    # GND2  (isolated ground)
u1[10] += NC         # OUTF  (unused)
u1[11] += NC         # OUTE  (unused)
u1[12] += NC         # OUTD  (unused)
u1[13] += NC         # OUTC  (unused)
u1[14] += rx_d       # OUTB  -> primary RXD
u1[15] += iso_tx_d   # OUTA  -> isolated TXD to transceiver
u1[16] += iso_vdd    # Vcc2  (isolated supply)

# ============================================================
# SN65HVD230 - CAN transceiver (isolated side)
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[1] += iso_tx_d    # D     (TXD from isolator)
u2[2] += iso_gnd     # GND
u2[3] += iso_vdd     # VCC   (isolated 3.3 V)
u2[4] += iso_rx_d    # R     (RXD back to isolator)
u2[5] += iso_vref    # VREF  (VCC/2 reference)
u2[6] += can_l       # CANL
u2[7] += can_h       # CANH
u2[8] += iso_gnd     # RS    = GND -> high-speed mode

# ============================================================
# NXE1S0303MC - isolated DC-DC (3.3 V -> 3.3 V, 1 W)
# ============================================================
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u3[1]  += gnd        # -VIN  (primary negative)
u3[3]  += vdd        # +VIN  (primary positive)
u3[7]  += iso_gnd    # -VOUT (secondary negative)
u3[8]  += iso_vdd    # +VOUT (secondary positive)
u3[14] += NC         # NC

# ============================================================
# Decoupling capacitors (100 nF on every supply pair)
# ============================================================
c1 = C_0805(value="100nF"); c1[1] += vdd;     c1[2] += gnd       # ISO7741 Vcc1/GND1
c2 = C_0805(value="100nF"); c2[1] += iso_vdd; c2[2] += iso_gnd   # ISO7741 Vcc2/GND2
c3 = C_0805(value="100nF"); c3[1] += iso_vdd; c3[2] += iso_gnd   # SN65HVD230 VCC/GND
c4 = C_0805(value="100nF"); c4[1] += vdd;     c4[2] += gnd       # NXE1S0303MC primary input
c5 = C_0805(value="100nF"); c5[1] += iso_vref; c5[2] += iso_gnd  # VREF bypass

# ============================================================
# CAN bus termination (120 ohm across CANH/CANL)
# ============================================================
r_term = R_0805(value="120")
r_term[1] += can_h
r_term[2] += can_l

ERC()
