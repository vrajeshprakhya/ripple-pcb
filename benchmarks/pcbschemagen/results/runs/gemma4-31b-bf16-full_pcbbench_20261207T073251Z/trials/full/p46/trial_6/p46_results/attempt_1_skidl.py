from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd_in = Net("TXD")
rxd_out = Net("RXD")

# Isolated Nets
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
txd_iso = Net("TXD_ISO")
rxd_iso = Net("RXD_ISO")

can_h = Net("CANH")
can_l = Net("CANL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[1] += gnd
dcdc[3] += vdd
dcdc[7] += gnd_iso
dcdc[8] += vdd_iso
dcdc[14] += NC

# Digital Isolator
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd
iso[8] += gnd
iso[16] += vdd_iso
iso[9] += gnd_iso

# Channel A: TXD (Primary -> Secondary)
iso[2] += txd_in
iso[15] += txd_iso

# Channel B: RXD (Secondary -> Primary)
iso[3] += rxd_iso
iso[14] += rxd_out

# Unused channels mark as NC
iso[4] += NC
iso[5] += NC
iso[6] += NC
iso[7] += NC
iso[10] += NC
iso[11] += NC
iso[12] += NC
iso[13] += NC

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[1] += txd_iso
can_trv[2] += gnd_iso
can_trv[3] += vdd_iso
can_trv[4] += rxd_iso
can_trv[5] += NC
can_trv[6] += can_l
can_trv[7] += can_h
can_trv[8] += gnd_iso # High speed mode

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vdd
c_pri[2] += gnd

c_sec_iso = C_0805(value="100nF")
c_sec_iso[1] += vdd_iso
c_sec_iso[2] += gnd_iso

c_sec_can = C_0805(value="100nF")
c_sec_can[1] += vdd_iso
c_sec_can[2] += gnd_iso

ERC()
