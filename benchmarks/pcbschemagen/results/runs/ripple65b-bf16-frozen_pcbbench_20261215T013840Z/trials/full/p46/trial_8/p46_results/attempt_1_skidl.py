from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
# Primary (logic) domain
vdd     = Net("VDD")          # 3.3V primary supply
gnd     = Net("GND")          # primary ground
txd     = Net("TXD")          # primary TXD input
rxd     = Net("RXD")          # primary RXD output

# Secondary (isolated) domain
iso_vdd = Net("ISO_VDD")      # isolated 3.3V
iso_gnd = Net("ISO_GND")      # isolated ground
can_txd = Net("CAN_TXD")      # isolated TXD (to transceiver D)
can_rxd = Net("CAN_RXD")      # isolated RXD (from transceiver R)

# Outputs
canh = Net("CANH")
canl = Net("CANL")

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# U1: ISO7741 - 6-channel digital isolator (only 2 channels used)
# ------------------------------------------------------------------
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd          # Vcc1
u1[2]  += txd          # INA  <- primary TXD
u1[3]  += can_rxd      # INB  <- isolated RXD (from transceiver)
u1[4]  += NC           # INC unused
u1[5]  += NC           # IND unused
u1[6]  += NC           # INE unused
u1[7]  += NC           # INF unused
u1[8]  += gnd          # GND1
u1[9]  += iso_gnd      # GND2
u1[10] += NC           # OUTF unused
u1[11] += NC           # OUTE unused
u1[12] += NC           # OUTD unused
u1[13] += NC           # OUTC unused
u1[14] += rxd          # OUTB -> primary RXD
u1[15] += can_txd      # OUTA -> isolated TXD (to transceiver)
u1[16] += iso_vdd      # Vcc2

# Decoupling for ISO7741 (primary side)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Decoupling for ISO7741 (secondary side)
c2 = C_0805(value="100nF")
c2[1] += iso_vdd
c2[2] += iso_gnd

# ------------------------------------------------------------------
# U2: SN65HVD230 - 3.3V CAN transceiver (isolated side)
# ------------------------------------------------------------------
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[1] += can_txd       # D  <- isolated TXD
u2[2] += iso_gnd       # GND
u2[3] += iso_vdd       # VCC
u2[4] += can_rxd       # R  -> isolated RXD
u2[5] += NC            # VREF (unused)
u2[6] += canl          # CANL output
u2[7] += canh          # CANH output
u2[8] += iso_gnd       # RS tied to GND -> high-speed mode

# Decoupling for SN65HVD230
c3 = C_0805(value="100nF")
c3[1] += iso_vdd
c3[2] += iso_gnd

# ------------------------------------------------------------------
# U3: NXE1S0303MC - 1W isolated DC-DC (3.3V -> 3.3V)
# ------------------------------------------------------------------
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u3[1] += gnd           # -VIN (primary negative)
u3[3] += vdd           # +VIN (primary positive)
u3[7] += iso_gnd       # -VOUT (secondary negative)
u3[8] += iso_vdd       # +VOUT (secondary positive)
u3[14] += NC           # NC pin

# Decoupling for NXE1S0303MC (primary side)
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

# Decoupling for NXE1S0303MC (secondary side)
c5 = C_0805(value="100nF")
c5[1] += iso_vdd
c5[2] += iso_gnd

ERC()
