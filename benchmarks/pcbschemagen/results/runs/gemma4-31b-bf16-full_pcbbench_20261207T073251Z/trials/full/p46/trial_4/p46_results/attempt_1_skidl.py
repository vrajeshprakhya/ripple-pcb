from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")

canh = Net("CANH")
canl = Net("CANL")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
iso_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_dcdc[1] += gnd
iso_dcdc[3] += vdd
iso_dcdc[7] += gnd_iso
iso_dcdc[8] += vdd_iso
iso_dcdc[14] += NC

# Digital Isolators
# ISO7741 is unidirectional (Side 1 -> Side 2)
# We need one for TX (Primary -> Secondary) and one for RX (Secondary -> Primary)
# Pins: 1:Vcc1, 8:GND1, 16:Vcc2, 9:GND2, 2:INA...7:INF, 15:OUTA...10:OUTF
iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_tx[1] += vdd
iso_tx[8] += gnd
iso_tx[16] += vdd_iso
iso_tx[9] += gnd_iso
iso_tx[2] += txd        # INA
iso_tx[15] += Net("TXD_ISO") # OUTA
# Mark unused pins NC
for p in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    iso_tx[p] += NC

iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_rx[1] += vdd_iso
iso_rx[8] += gnd_iso
iso_rx[16] += vdd
iso_rx[9] += gnd
iso_rx[2] += Net("RXD_ISO") # INA (from transceiver side)
iso_rx[15] += rxd           # OUTA (to controller side)
# Mark unused pins NC
for p in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    iso_rx[p] += NC

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[1] += Net("TXD_ISO")
can_trv[2] += gnd_iso
can_trv[3] += vdd_iso
can_trv[4] += Net("RXD_ISO")
can_trv[5] += NC        # VREF unused
can_trv[6] += canl
can_trv[7] += canh
can_trv[8] += gnd_iso    # High-speed mode

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vdd
c_pri[2] += gnd

c_iso_iso = C_0805(value="100nF")
c_iso_iso[1] += vdd_iso
c_iso_iso[2] += gnd_iso

c_iso_trv = C_0805(value="100nF")
c_iso_trv[1] += vdd_iso
c_iso_trv[2] += gnd_iso

ERC()
