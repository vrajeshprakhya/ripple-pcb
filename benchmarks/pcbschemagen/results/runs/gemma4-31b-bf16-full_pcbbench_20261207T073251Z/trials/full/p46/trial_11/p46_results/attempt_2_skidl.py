from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

# Isolated Nets
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
canh = Net("CANH")
canl = Net("CANL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated DC-DC Converter
iso_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_dcdc[3] += vdd        # +VIN
iso_dcdc[1] += gnd        # -VIN
iso_dcdc[8] += vdd_iso    # +VOUT
iso_dcdc[7] += gnd_iso    # -VOUT
iso_dcdc[14] += NC        # NC pin

# Digital Isolator for TX (Primary -> Secondary)
iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_tx[1] += vdd          # Vcc1
iso_tx[8] += gnd          # GND1
iso_tx[16] += vdd_iso     # Vcc2
iso_tx[9] += gnd_iso      # GND2
iso_tx[2] += txd          # INA
tx_isolated = Net("TX_ISO")
iso_tx[15] += tx_isolated # OUTA

# Digital Isolator for RX (Secondary -> Primary)
iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_rx[1] += vdd_iso      # Vcc1 (Transceiver side)
iso_rx[8] += gnd_iso      # GND1 (Transceiver side)
iso_rx[16] += vdd         # Vcc2 (MCU side)
iso_rx[9] += gnd          # GND2 (MCU side)
rx_isolated = Net("RX_ISO")
iso_rx[2] += rx_isolated  # INA
iso_rx[15] += rxd          # OUTA

# Explicitly mark all other ISO7741 pins as NC to satisfy ERC
# Pins: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 
#       9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
for iso in [iso_tx, iso_rx]:
    # We already connected 1, 2, 8, 9, 15, 16
    for pin in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
        iso[pin] += NC

# CAN Transceiver
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso       # VCC
u_can[2] += gnd_iso       # GND
u_can[1] += tx_isolated    # D (TXD input)
u_can[4] += rx_isolated    # R (RXD output)
u_can[8] += gnd_iso       # RS (High speed)
u_can[7] += canh          # CANH
u_can[6] += canl          # CANL
u_can[5] += NC            # VREF

# Decoupling Capacitors
c_pri = C_0805(value="100nF")
c_pri[1] += vdd
c_pri[2] += gnd

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_iso
c_sec[2] += gnd_iso

ERC()
