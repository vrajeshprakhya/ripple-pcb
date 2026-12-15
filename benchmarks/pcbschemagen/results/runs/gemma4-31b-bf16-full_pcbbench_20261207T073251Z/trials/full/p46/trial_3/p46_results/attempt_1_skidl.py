from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
txd_in = Net("TXD")
rxd_out = Net("RXD")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
can_h = Net("CANH")
can_l = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[3] += vdd
u_dcdc[1] += gnd
u_dcdc[8] += vdd_iso
u_dcdc[7] += gnd_iso
u_dcdc[14] += NC

# Digital Isolator
# Pins: 1:Vcc1, 8:GND1, 16:Vcc2, 9:GND2, 2:INA, 15:OUTA, 3:INB, 14:OUTB
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_iso
u_iso[9] += gnd_iso

# TX Path: MCU -> ISO -> Transceiver
u_iso[2] += txd_in      # INA
iso_txd_out = Net("ISO_TXD_OUT")
u_iso[15] += iso_txd_out # OUTA

# RX Path: Transceiver -> ISO -> MCU
iso_rxd_in = Net("ISO_RXD_IN")
u_iso[3] += iso_rxd_in   # INB
u_iso[14] += rxd_out     # OUTB

# Unused ISO pins
u_iso[4] += NC # INC
u_iso[5] += NC # IND
u_iso[6] += NC # INE
u_iso[7] += NC # INF
u_iso[10] += NC # OUTF
u_iso[11] += NC # OUTE
u_iso[12] += NC # OUTD
u_iso[13] += NC # OUTC

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 6:CANL, 7:CANH, 8:RS
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso
u_can[2] += gnd_iso
u_can[1] += iso_txd_out # D (TX input)
u_can[4] += iso_rxd_in  # R (RX output)
u_can[6] += can_l
u_can[7] += can_h
u_can[8] += gnd_iso     # RS to GND for high-speed
u_can[5] += NC          # VREF unused

# --- Decoupling Capacitors ---
# 100nF for ISO7741 Side 1
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

# 100nF for ISO7741 Side 2
c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

# 100nF for SN65HVD230
c_can = C_0805(value="100nF")
c_can[1] += vdd_iso
c_can[2] += gnd_iso

ERC()
