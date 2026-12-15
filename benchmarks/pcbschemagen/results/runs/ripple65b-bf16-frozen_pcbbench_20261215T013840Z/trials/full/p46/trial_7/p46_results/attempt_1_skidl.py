from skidl import *

# ============================================================
# Nets
# ============================================================
# Primary (logic) domain
vin    = Net("VIN")        # 3.3V primary supply
gnd    = Net("GND")        # primary ground
txd    = Net("TXD")        # CAN TX from controller (input)
rxd    = Net("RXD")        # CAN RX to controller (output)

# Secondary (isolated) domain
vdd_sec = Net("VDD_SEC")   # isolated +3.3V from NXE1S0303MC
gnd_sec = Net("GND_SEC")   # isolated ground
canh    = Net("CANH")      # CAN high bus line
canl    = Net("CANL")      # CAN low bus line

# ============================================================
# Templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# U1: ISO7741 - 6-channel digital isolator
#   Ch A: INA(2) -> OUTA(15)  : TXD  -> SN65HVD230 D
#   Ch B: INB(3) -> OUTB(14)  : SN65HVD230 R -> RXD
# ============================================================
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vin                 # Vcc1
u1[2]  += txd                 # INA  (TXD in)
u1[3]  += Net("ISO_R")        # INB  (RXD from transceiver)
u1[4]  += NC                  # INC  unused
u1[5]  += NC                  # IND  unused
u1[6]  += NC                  # INE  unused
u1[7]  += NC                  # INF  unused
u1[8]  += gnd                 # GND1
u1[9]  += gnd_sec             # GND2
u1[10] += NC                  # OUTF unused
u1[11] += NC                  # OUTE unused
u1[12] += NC                  # OUTD unused
u1[13] += NC                  # OUTC unused
u1[14] += rxd                 # OUTB (RXD out)
u1[15] += Net("ISO_D")        # OUTA (TXD to transceiver)
u1[16] += vdd_sec             # Vcc2

# ============================================================
# U2: NXE1S0303MC - isolated 3.3V->3.3V DC/DC
# ============================================================
u2 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u2[1]  += gnd                 # -VIN (primary negative)
u2[3]  += vin                 # +VIN (primary positive)
u2[7]  += gnd_sec             # -VOUT (secondary negative)
u2[8]  += vdd_sec             # +VOUT (secondary positive)
u2[14] += NC                  # NC

# ============================================================
# U3: SN65HVD230 - CAN transceiver (secondary side)
# ============================================================
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += u1[15]               # D   <- isolated TXD
u3[2] += gnd_sec              # GND
u3[3] += vdd_sec              # VCC
u3[4] += u1[3]                # R   -> isolated RXD
u3[5] += NC                   # VREF unused
u3[6] += canl                 # CANL
u3[7] += canh                 # CANH
u3[8] += gnd_sec              # RS = GND -> high-speed mode

# ============================================================
# Decoupling capacitors (100nF on every IC supply/ground pair)
# ============================================================
# ISO7741 - primary side
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# ISO7741 - secondary side
c2 = C_0805(value="100nF")
c2[1] += vdd_sec
c2[2] += gnd_sec

# NXE1S0303MC - primary side
c3 = C_0805(value="100nF")
c3[1] += vin
c3[2] += gnd

# NXE1S0303MC - secondary side
c4 = C_0805(value="100nF")
c4[1] += vdd_sec
c4[2] += gnd_sec

# SN65HVD230 - secondary side
c5 = C_0805(value="100nF")
c5[1] += vdd_sec
c5[2] += gnd_sec

# Extra bulk decoupling on isolated rail
c6 = C_0805(value="100nF")
c6[1] += vdd_sec
c6[2] += gnd_sec

ERC()
