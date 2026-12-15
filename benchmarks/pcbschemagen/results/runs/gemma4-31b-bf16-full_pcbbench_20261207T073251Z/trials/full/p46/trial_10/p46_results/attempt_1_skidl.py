from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

canh = Net("CANH")
canl = Net("CANL")

# Isolated Nets
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# DC-DC Converter: NXE1S0303MC
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[3] += vdd
u_dcdc[1] += gnd
u_dcdc[8] += vdd_iso
u_dcdc[7] += gnd_iso
u_dcdc[14] += NC

# Digital Isolator: ISO7741
# Pins: 1:Vcc1, 8:GND1, 16:Vcc2, 9:GND2
# Channels: 2(INA)->15(OUTA), 3(INB)->14(OUTB)
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_iso
u_iso[9] += gnd_iso

# Signal routing through isolator
u_iso[2] += txd        # INA
u_iso[15] += Net("ISO_TX") # OUTA
u_iso[3] += Net("ISO_RX")  # INB
u_iso[14] += rxd       # OUTB

# Mark unused isolator pins as NC
u_iso[4] += NC # INC
u_iso[5] += NC # IND
u_iso[6] += NC # INE
u_iso[7] += NC # INF
u_iso[10] += NC # OUTF
u_iso[11] += NC # OUTE
u_iso[12] += NC # OUTD
u_iso[13] += NC # OUTC

# CAN Transceiver: SN65HVD230
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 6:CANL, 7:CANH, 8:RS
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso
u_can[2] += gnd_iso
u_can[1] += Net("ISO_TX")
u_can[4] += Net("ISO_RX")
u_can[6] += canl
u_can[7] += canh
u_can[8] += gnd_iso # High speed mode
u_can[5] += NC      # VREF

# Decoupling Capacitors
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

# Additional bulk caps for DC-DC stability
c_in = C_0805(value="10uF")
c_in[1] += vdd
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd_iso
c_out[2] += gnd_iso

ERC()
