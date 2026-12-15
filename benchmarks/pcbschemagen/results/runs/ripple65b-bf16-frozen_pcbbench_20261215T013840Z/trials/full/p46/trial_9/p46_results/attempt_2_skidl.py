from skidl import *

# Nets
vdd     = Net("VDD")
gnd     = Net("GND")
txd     = Net("TXD")
rxd     = Net("RXD")
canh    = Net("CANH")
canl    = Net("CANL")

# Isolated secondary domain
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC converter (primary -> secondary)
u4 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u4[1] += gnd       # -VIN
u4[3] += vdd       # +VIN
u4[7] += gnd_iso   # -VOUT
u4[8] += vdd_iso   # +VOUT
u4[14] += NC

# ISO7741 U1: primary -> secondary (TX path)
u1 = Part("test", "ISO7741", footprint="test:ISO7741")
u1[1] += vdd       # Vcc1
u1[2] += txd       # INA
u1[8] += gnd       # GND1
u1[9] += gnd_iso   # GND2
u1[15] += NC       # OUTA (will be connected to U3 later)
u1[16] += vdd_iso  # Vcc2
u1[3,4,5,6,7,10,11,12,13,14] += NC

# ISO7741 U2: secondary -> primary (RX path, supplies swapped)
u2 = Part("test", "ISO7741", footprint="test:ISO7741")
u2[1] += vdd_iso   # Vcc1 (secondary supply)
u2[2] += NC        # INA (will be connected to U3 later)
u2[8] += gnd_iso   # GND1
u2[9] += gnd       # GND2 (primary supply ground)
u2[15] += rxd      # OUTA
u2[16] += vdd      # Vcc2 (primary supply)
u2[3,4,5,6,7,10,11,12,13,14] += NC

# SN65HVD230 CAN transceiver
u3 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u3[1] += u1[15]    # D <- U1 OUTA
u3[2] += gnd_iso   # GND
u3[3] += vdd_iso   # VCC
u3[4] += u2[2]     # R -> U2 INA
u3[5] += NC        # VREF
u3[6] += canl      # CANL
u3[7] += canh      # CANH
u3[8] += gnd_iso   # RS (high-speed mode)

# Decoupling capacitors (100 nF)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vdd_iso
c5[2] += gnd_iso

c6 = C_0805(value="100nF")
c6[1] += vdd
c6[2] += gnd

c7 = C_0805(value="100nF")
c7[1] += vdd_iso
c7[2] += gnd_iso

ERC()
