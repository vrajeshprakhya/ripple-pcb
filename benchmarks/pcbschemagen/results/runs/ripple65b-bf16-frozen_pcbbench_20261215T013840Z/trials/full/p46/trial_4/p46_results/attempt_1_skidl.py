from skidl import *

# ============================================================
# Nets
# ============================================================
# Primary (logic) domain
vdd     = Net("VDD")
gnd     = Net("GND")
txd     = Net("TXD")
rxd     = Net("RXD")

# Secondary (isolated) domain
vdd2    = Net("VDD2")
gnd2    = Net("GND2")

# Internal signal nets across the isolation barrier
txd_sec = Net("TXD_SEC")
rxd_sec = Net("RXD_SEC")

# Output bus nets
canh    = Net("CANH")
canl    = Net("CANL")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Isolated DC-DC converter: NXE1S0303MC
#   Primary: +VIN=3.3V, -VIN=GND
#   Secondary: +VOUT=VDD2, -VOUT=GND2
# ============================================================
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u3[1]  += gnd      # -VIN
u3[3]  += vdd      # +VIN
u3[7]  += gnd2     # -VOUT
u3[8]  += vdd2     # +VOUT
u3[14] += NC       # NC

# ============================================================
# Digital isolator: ISO7741
#   Side 1 (primary): Vcc1=VDD, GND1=GND
#   Side 2 (secondary): Vcc2=VDD2, GND2=GND2
#   Channel A: INA(TXD) -> OUTA -> SN65HVD230 D
#   Channel B: INB(R)   <- OUTB -> RXD
# ============================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd       # Vcc1
u1[2]  += txd       # INA  (primary input, TXD)
u1[3]  += rxd_sec   # INB  (primary input, from SN65HVD230 R)
u1[4]  += NC        # INC
u1[5]  += NC        # IND
u1[6]  += NC        # INE
u1[7]  += NC        # INF
u1[8]  += gnd       # GND1
u1[9]  += gnd2      # GND2
u1[10] += NC        # OUTF
u1[11] += NC        # OUTE
u1[12] += NC        # OUTD
u1[13] += NC        # OUTC
u1[14] += rxd       # OUTB (secondary output -> RXD)
u1[15] += txd_sec   # OUTA (secondary output -> SN65HVD230 D)
u1[16] += vdd2      # Vcc2

# ============================================================
# CAN transceiver: SN65HVD230 (secondary side)
# ============================================================
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[1] += txd_sec    # D   (TX data input from isolator)
u2[2] += gnd2       # GND
u2[3] += vdd2       # VCC (isolated 3.3V)
u2[4] += rxd_sec    # R   (RX data output to isolator)
u2[5] += NC         # VREF (unused)
u2[6] += canl       # CANL
u2[7] += canh       # CANH
u2[8] += gnd2       # RS  (tie to GND = high-speed mode)

# ============================================================
# CAN bus differential termination (120 ohm)
# ============================================================
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

# ============================================================
# Decoupling capacitors (100nF) - one per IC per supply
# ============================================================
# ISO7741 primary side
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ISO7741 secondary side
c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

# SN65HVD230
c3 = C_0805(value="100nF")
c3[1] += vdd2
c3[2] += gnd2

# NXE1S0303MC primary side
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

ERC()
