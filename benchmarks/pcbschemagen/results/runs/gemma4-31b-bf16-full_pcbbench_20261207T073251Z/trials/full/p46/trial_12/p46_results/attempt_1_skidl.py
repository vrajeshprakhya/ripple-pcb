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
canh = Net("CANH")
canl = Net("CANL")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Components ---

# Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[1] += gnd
u_dcdc[3] += vdd
u_dcdc[7] += gnd_iso
u_dcdc[8] += vdd_iso
u_dcdc[14] += NC

# Digital Isolator
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 
#       9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_iso
u_iso[9] += gnd_iso

# Signal routing through isolator
u_iso[2] += txd_in      # INA: TX from MCU
u_iso[15] += Net("TXD_ISO") # OUTA: TX to Transceiver
u_iso[3] += Net("RXD_ISO")   # INB: RX from Transceiver
u_iso[14] += rxd_out    # OUTB: RX to MCU

# Mark unused isolator channels as NC
u_iso[4] += NC  # INC
u_iso[13] += NC # OUTC
u_iso[5] += NC  # IND
u_iso[12] += NC # OUTD
u_iso[6] += NC  # INE
u_iso[11] += NC # OUTE
u_iso[7] += NC  # INF
u_iso[10] += NC # OUTF

# CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso
u_can[2] += gnd_iso
u_can[8] += gnd_iso     # RS to GND for high-speed mode
u_can[1] += Net("TXD_ISO")
u_can[4] += Net("RXD_ISO")
u_can[6] += canl
u_can[7] += canh
u_can[5] += NC          # VREF unused

# --- Decoupling Capacitors ---
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

c_can = C_0805(value="100nF")
c_can[1] += vdd_iso
c_can[2] += gnd_iso

ERC()
