from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

canh = Net("CANH")
canl = Net("CANL")

# Isolated Nets
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[3] += vdd
u_dcdc[1] += gnd
u_dcdc[8] += vdd_sec
u_dcdc[7] += gnd_sec
u_dcdc[14] += NC

# DC-DC Filtering
c_in = C_0805(value="10uF")
c_in[1] += vdd
c_in[2] += gnd

c_out = C_0805(value="10uF")
c_out[1] += vdd_sec
c_out[2] += gnd_sec

# 2. Digital Isolator
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_sec
u_iso[9] += gnd_sec

# Signal Routing
u_iso[2] += txd        # INA (Primary TX)
u_iso[15] += Net("ISO_TX") # OUTA (Secondary TX)
u_iso[3] += Net("ISO_RX")  # INB (Secondary RX)
u_iso[14] += rxd       # OUTB (Primary RX)

# Unused pins to NC
u_iso[4] += NC # INC
u_iso[5] += NC # IND
u_iso[6] += NC # INE
u_iso[7] += NC # INF
u_iso[10] += NC # OUTF
u_iso[11] += NC # OUTE
u_iso[12] += NC # OUTD
u_iso[13] += NC # OUTC

# Isolator Decoupling
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# 3. CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_sec
u_can[2] += gnd_sec
u_can[8] += gnd_sec    # High speed mode
u_can[1] += Net("ISO_TX") # TXD input from isolator
u_can[4] += Net("ISO_RX") # RXD output to isolator
u_can[7] += canh
u_can[6] += canl
u_can[5] += NC         # VREF unused

# Transceiver Decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd_sec
c_can[2] += gnd_sec

ERC()
