from skidl import *

# ============================================================
#  Fully Isolated CAN Interface
#  ISO7741 + SN65HVD230 + NXE1S0303MC
# ============================================================

# ---------------- Nets ----------------
vdd     = Net("VDD")        # Primary 3.3V supply (input)
gnd     = Net("GND")        # Primary ground (input)
txd     = Net("TXD")        # CAN TX input (primary side)
rxd     = Net("RXD")        # CAN RX output (primary side)
canh    = Net("CANH")       # Isolated CAN high output
canl    = Net("CANL")       # Isolated CAN low output
iso_vdd = Net("ISO_VDD")    # Isolated 3.3V rail (secondary)
iso_gnd = Net("ISO_GND")    # Isolated ground (secondary)
vref    = Net("VREF")       # SN65HVD230 VCC/2 reference output

# ---------------- Templates ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Parts ----------------
u1 = Part("test", "ISO7741",     footprint="test:ISO7741")     # Digital isolator
u2 = Part("test", "SN65HVD230",  footprint="test:SN65HVD230")  # CAN transceiver
u3 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC") # Isolated DC-DC

# ---------------- ISO7741 (u1) ----------------
# Side 1 (primary): Vcc1=1, GND1=8 ; Side 2 (secondary): Vcc2=16, GND2=9
u1[1]  += vdd        # Vcc1
u1[2]  += txd        # INA  -> TX direction (primary in)
u1[3]  += rxd        # INB  -> RX direction (primary out)
u1[4]  += NC         # INC unused
u1[5]  += NC         # IND unused
u1[6]  += NC         # INE unused
u1[7]  += NC         # INF unused
u1[8]  += gnd        # GND1
u1[9]  += iso_gnd    # GND2
u1[10] += NC         # OUTF unused
u1[11] += NC         # OUTE unused
u1[12] += NC         # OUTD unused
u1[13] += NC         # OUTC unused
u1[14] += u2[4]      # OUTB -> SN65HVD230 R (RX from bus)
u1[15] += u2[1]      # OUTA -> SN65HVD230 D (TX to bus)
u1[16] += iso_vdd    # Vcc2

# ---------------- SN65HVD230 (u2) ----------------
u2[1]  += u1[15]     # D   (TX data in from isolator)
u2[2]  += iso_gnd    # GND
u2[3]  += iso_vdd    # VCC (3.3V isolated)
u2[4]  += u1[14]     # R   (RX data out to isolator)
u2[5]  += vref       # VREF (VCC/2 reference)
u2[6]  += canl       # CANL bus output
u2[7]  += canh       # CANH bus output
u2[8]  += iso_gnd    # RS = GND -> high-speed mode

# ---------------- NXE1S0303MC (u3) ----------------
# Pins: 1=-VIN, 3=+VIN, 7=-VOUT, 8=+VOUT, 14=NC
u3[1]  += gnd        # -VIN (primary ground)
u3[3]  += vdd        # +VIN (primary 3.3V)
u3[7]  += iso_gnd    # -VOUT (secondary ground)
u3[8]  += iso_vdd    # +VOUT (secondary 3.3V)
u3[14] += NC         # NC

# ---------------- Decoupling capacitors (100nF each) ----------------
# ISO7741 primary side
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ISO7741 secondary side
c2 = C_0805(value="100nF")
c2[1] += iso_vdd
c2[2] += iso_gnd

# SN65HVD230 supply
c3 = C_0805(value="100nF")
c3[1] += iso_vdd
c3[2] += iso_gnd

# NXE1S0303MC primary side
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

# NXE1S0303MC secondary side
c5 = C_0805(value="100nF")
c5[1] += iso_vdd
c5[2] += iso_gnd

# VREF bypass (SN65HVD230 pin 5)
c6 = C_0805(value="100nF")
c6[1] += u2[5]
c6[2] += iso_gnd

ERC()
