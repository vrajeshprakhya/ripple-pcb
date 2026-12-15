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
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd
iso_pwr[1] += gnd
iso_pwr[8] += vdd_iso
iso_pwr[7] += gnd_iso
iso_pwr[14] += NC

# Digital Isolator
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 
#       9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
iso_dig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig[1] += vdd
iso_dig[8] += gnd
iso_dig[16] += vdd_iso
iso_dig[9] += gnd_iso

# Signal Routing: TXD (Primary -> Secondary)
iso_dig[2] += txd      # INA
iso_tx_out = Net("ISO_TX_OUT")
iso_dig[15] += iso_tx_out # OUTA

# Signal Routing: RXD (Secondary -> Primary)
iso_rx_in = Net("ISO_RX_IN")
iso_dig[3] += iso_rx_in  # INB
iso_dig[14] += rxd       # OUTB

# Unused Isolator Pins
iso_dig[4] += NC # INC
iso_dig[5] += NC # IND
iso_dig[6] += NC # INE
iso_dig[7] += NC # INF
iso_dig[10] += NC # OUTF
iso_dig[11] += NC # OUTE
iso_dig[12] += NC # OUTD
iso_dig[13] += NC # OUTC

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_iso
can_trv[2] += gnd_iso
can_trv[1] += iso_tx_out # D (TX input)
can_trv[4] += iso_rx_in   # R (RX output)
can_trv[8] += gnd_iso     # RS (High speed mode)
can_trv[7] += canh
can_trv[6] += canl
can_trv[5] += NC         # VREF

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vdd
c_pri[2] += gnd

c_sec1 = C_0805(value="100nF")
c_sec1[1] += vdd_iso
c_sec1[2] += gnd_iso

c_sec2 = C_0805(value="100nF")
c_sec2[1] += vdd_iso
c_sec2[2] += gnd_iso

ERC()
