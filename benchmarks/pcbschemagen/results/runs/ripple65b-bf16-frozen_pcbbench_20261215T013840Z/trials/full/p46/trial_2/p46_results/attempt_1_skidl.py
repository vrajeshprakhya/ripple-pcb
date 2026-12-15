from skidl import *

# ---------------- Nets ----------------
vdd       = Net("VDD")
gnd       = Net("GND")
txd       = Net("TXD")
rxd       = Net("RXD")
canh      = Net("CANH")
canl      = Net("CANL")

# Isolated secondary domain
vdd_iso   = Net("VDD_ISO")
gnd_iso   = Net("GND_ISO")
txd_iso   = Net("TXD_ISO")
rxd_iso   = Net("RXD_ISO")

# ---------------- Templates ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- ISO7741 (digital isolator) ----------------
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1]  += vdd          # Vcc1
u1[2]  += txd          # INA  (TXD from controller)
u1[3]  += rxd_iso      # INB  (RXD from transceiver)
u1[4]  += NC           # INC
u1[5]  += NC           # IND
u1[6]  += NC           # INE
u1[7]  += NC           # INF
u1[8]  += gnd          # GND1
u1[9]  += gnd_iso      # GND2
u1[10] += NC           # OUTF
u1[11] += NC           # OUTE
u1[12] += NC           # OUTD
u1[13] += NC           # OUTC
u1[14] += rxd          # OUTB (RXD to controller)
u1[15] += txd_iso      # OUTA (TXD to transceiver)
u1[16] += vdd_iso      # Vcc2

# ---------------- SN65HVD230 (CAN transceiver) ----------------
u2 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u2[1] += txd_iso       # D   (TXD input)
u2[2] += gnd_iso       # GND
u2[3] += vdd_iso       # VCC
u2[4] += rxd_iso       # R   (RXD output)
u2[5] += NC            # VREF (unused)
u2[6] += canl          # CANL
u2[7] += canh          # CANH
u2[8] += gnd_iso       # RS -> GND for high-speed mode

# ---------------- NXE1S0303MC (isolated DC-DC) ----------------
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u3[1]  += gnd          # -VIN (primary negative)
u3[3]  += vdd          # +VIN (primary positive)
u3[7]  += gnd_iso      # -VOUT (secondary negative)
u3[8]  += vdd_iso      # +VOUT (secondary positive)
u3[14] += NC           # NC

# ---------------- Decoupling capacitors ----------------
# Primary side decoupling
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Secondary side decoupling (ISO7741 side 2 + SN65HVD230)
c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

ERC()
