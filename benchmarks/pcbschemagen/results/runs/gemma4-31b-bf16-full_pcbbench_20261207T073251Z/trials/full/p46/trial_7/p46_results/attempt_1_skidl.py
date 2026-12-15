from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

canh = Net("CANH")
canl = Net("CANL")

# Isolated Domain Nets
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Isolated DC-DC Converter
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd
iso_pwr[1] += gnd
iso_pwr[8] += vdd_sec
iso_pwr[7] += gnd_sec
iso_pwr[14] += NC

# 2. Digital Isolator
# Pins: 1:Vcc1, 8:GND1, 16:Vcc2, 9:GND2
# Channels: INA(2)->OUTA(15), INB(3)->OUTB(14)
iso_dig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig[1] += vdd
iso_dig[8] += gnd
iso_dig[16] += vdd_sec
iso_dig[9] += gnd_sec

# Signal routing: TXD (Pri -> Sec)
iso_dig[2] += txd      # INA
# Signal routing: RXD (Sec -> Pri)
iso_dig[14] += rxd     # OUTB

# Unused pins of ISO7741
iso_dig[3] += NC       # INB (used for RX path, but INB is input side 1)
# Correction: ISO7741 is unidirectional. 
# For RX: SN65HVD230[R] -> ISO7741[INB] -> ISO7741[OUTB] -> MCU[RXD]
# Let's re-assign:
# Channel A: Primary TXD (2) -> Secondary (15)
# Channel B: Secondary RX (3) -> Primary (14)
iso_dig[2] += txd      # INA
iso_dig[15] += Net("ISO_TX_SEC")
iso_dig[3] += Net("ISO_RX_SEC") # INB
iso_dig[14] += rxd      # OUTB

# Mark other channels NC
iso_dig[4] += NC # INC
iso_dig[5] += NC # IND
iso_dig[6] += NC # INE
iso_dig[7] += NC # INF
iso_dig[10] += NC # OUTF
iso_dig[11] += NC # OUTE
iso_dig[12] += NC # OUTD
iso_dig[13] += NC # OUTC

# 3. CAN Transceiver
# Pins: 1:D, 2:GND, 3:VCC, 4:R, 6:CANL, 7:CANH, 8:RS
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += vdd_sec
can_trv[2] += gnd_sec
can_trv[1] += Net("ISO_TX_SEC") # D (TX input)
can_trv[4] += Net("ISO_RX_SEC") # R (RX output)
can_trv[6] += canl
can_trv[7] += canh
can_trv[8] += gnd_sec # RS to GND for high speed

# 4. Decoupling Capacitors (100nF)
c_pri = C_0805(value="100nF")
c_pri[1] += vdd
c_pri[2] += gnd

c_sec_iso = C_0805(value="100nF")
c_sec_iso[1] += vdd_sec
c_sec_iso[2] += gnd_sec

c_sec_can = C_0805(value="100nF")
c_sec_can[1] += vdd_sec
c_sec_can[2] += gnd_sec

ERC()
