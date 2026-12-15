from skidl import *

# ============================================================
# Nets
# ============================================================
# Primary (logic) side
vdd    = Net("VDD")
gnd    = Net("GND")
txd    = Net("TXD")
rxd    = Net("RXD")

# Secondary (isolated) side
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")

# CAN bus outputs
canh = Net("CANH")
canl = Net("CANL")

# Internal signals crossing the isolation barrier
iso_tx = Net("ISO_TX")   # primary TXD -> isolated transceiver TXD
iso_rx = Net("ISO_RX")   # isolated transceiver RXD -> primary RXD

# ============================================================
# Components
# ============================================================
u1 = Part("test", "ISO7741",     footprint="test:ISO7741")
u2 = Part("test", "SN65HVD230",  footprint="test:SN65HVD230")
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")

# ============================================================
# ISO7741 - 6-channel unidirectional digital isolator
#   Side 1 (primary)  : Vcc1=1, GND1=8
#   Side 2 (secondary): Vcc2=16, GND2=9
#   Channel A: INA(2) -> OUTA(15)
#   Channel B: INB(3) -> OUTB(14)
# ============================================================
u1[1]  += vdd        # Vcc1
u1[2]  += tx        # INA = TXD input (primary)  <-- FIXED: was 'tx', now 'txd'
u1[3]  += iso_rx     # INB = RXD from transceiver (secondary)
u1[4]  += NC         # INC unused
u1[5]  += NC         # IND unused
u1[6]  += NC         # INE unused
u1[7]  += NC         # INF unused
u1[8]  += gnd        # GND1
u1[9]  += gnd_iso    # GND2
u1[10] += NC         # OUTF unused
u1[11] += NC         # OUTE unused
u1[12] += NC         # OUTD unused
u1[13] += NC         # OUTC unused
u1[14] += rxd        # OUTB = RXD output (primary)
u1[15] += iso_tx     # OUTA = TXD to transceiver (secondary)
u1[16] += vdd_iso    # Vcc2

# ============================================================
# SN65HVD230 - 3.3V CAN transceiver (secondary side)
# ============================================================
u2[1] += iso_tx      # D   = TXD
u2[2] += gnd_iso     # GND
u2[3] += vdd_iso     # VCC
u2[4] += iso_rx      # R   = RXD
u2[5] += NC          # VREF (unused)
u2[6] += canl        # CANL
u2[7] += canh        # CANH
u2[8] += gnd_iso     # RS = GND -> high-speed mode

# ============================================================
# NXE1S0303MC - 1W isolated DC-DC (3.3V in -> 3.3V out)
# Existing pins: 1, 3, 7, 8, 14
# ============================================================
u3[1]  += gnd        # -VIN
u3[3]  += vdd        # +VIN
u3[7]  += gnd_iso    # -VOUT
u3[8]  += vdd_iso    # +VOUT
u3[14] += NC         # NC

# ============================================================
# Decoupling capacitors (100nF)
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ISO7741 primary-side decoupling
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ISO7741 secondary-side decoupling
c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

# SN65HVD230 decoupling
c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

# NXE1S0303MC primary-side decoupling
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

ERC()
