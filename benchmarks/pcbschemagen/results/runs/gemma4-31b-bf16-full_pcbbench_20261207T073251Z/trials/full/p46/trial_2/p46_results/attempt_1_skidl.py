from skidl import *

# Define Nets
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
txd_in = Net("TXD")
rxd_out = Net("RXD")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
can_h = Net("CANH")
can_l = Net("CANL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Primary Side Components ---

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
iso_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_dcdc[3] += vdd
iso_dcdc[1] += gnd
iso_dcdc[8] += vdd_sec
iso_dcdc[7] += gnd_sec
iso_dcdc[14] += NC

# Digital Isolator
# Pins: 1:Vcc1, 8:GND1, 16:Vcc2, 9:GND2
# Channels: INA(2)->OUTA(15), INB(3)->OUTB(14)
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd
iso[8] += gnd
iso[16] += vdd_sec
iso[9] += gnd_sec

# Unused pins of ISO7741
iso[4] += NC # INC
iso[5] += NC # IND
iso[6] += NC # INE
iso[7] += NC # INF
iso[13] += NC # OUTC
iso[12] += NC # OUTD
iso[11] += NC # OUTE
iso[10] += NC # OUTF

# --- Secondary Side Components ---

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 6:CANL, 7:CANH, 8:RS
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_sec
can_trv[2] += gnd_sec
can_trv[8] += gnd_sec # High speed mode
can_trv[6] += can_l
can_trv[7] += can_h
can_trv[5] += NC # VREF

# --- Signal Connections ---

# TX Path: MCU TXD -> Isolator Ch A -> Transceiver D
txd_in += iso[2]    # INA
iso[15] += can_trv[1] # OUTA -> D

# RX Path: Transceiver R -> Isolator Ch B -> MCU RXD
can_trv[4] += iso[3] # R -> INB
iso[14] += rxd_out   # OUTB -> RXD

# --- Decoupling Capacitors ---

# Primary side isolator decoupling
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

# Secondary side isolator decoupling
c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# Secondary side transceiver decoupling
c_can = C_0805(value="100nF")
c_can[1] += vdd_sec
c_can[2] += gnd_sec

ERC()
