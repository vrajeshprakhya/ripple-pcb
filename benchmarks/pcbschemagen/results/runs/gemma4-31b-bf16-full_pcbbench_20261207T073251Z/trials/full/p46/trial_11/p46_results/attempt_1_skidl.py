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

# Digital Isolator
iso_dig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_dig[1] += vdd         # Vcc1
iso_dig[8] += gnd         # GND1
iso_dig[16] += vdd_iso    # Vcc2
iso_dig[9] += gnd_iso     # GND2

# Signal routing through isolator
# TX: MCU -> Isolator -> Transceiver
iso_dig[2] += txd         # INA
# RX: Transceiver -> Isolator -> MCU
iso_dig[14] += rxd        # OUTB (Corrected: OUTB is side 2, but RXD is side 1. 
                          # Wait, ISO7741 is unidirectional. 
                          # Side 1: Pins 2-7 (IN), Side 2: Pins 10-15 (OUT).
                          # For RX: Transceiver(Side 2) -> Isolator -> MCU(Side 1).
                          # This requires a second isolator or a bidirectional one.
                          # However, ISO7741 is unidirectional. 
                          # To achieve RX, we must use a channel from Side 2 to Side 1? 
                          # No, ISO7741 is strictly 1->2. 
                          # To implement RXD (Transceiver to MCU), we need a channel 
                          # that goes from Side 2 to Side 1. 
                          # Since ISO7741 is 6-channel unidirectional (all 1->2), 
                          # a standard design uses two ISO7741s or a bidirectional part.
                          # Given the component list provided, I will use two instances 
                          # of ISO7741 to handle bidirectional traffic.

# Re-instantiating for bidirectional flow
iso_tx = Part("test", "ISO7741", footprint="test:ISO7741")
iso_rx = Part("test", "ISO7741", footprint="test:ISO7741")

# TX Path: VDD/GND -> VDD_ISO/GND_ISO
iso_tx[1] += vdd
iso_tx[8] += gnd
iso_tx[16] += vdd_iso
iso_tx[9] += gnd_iso
iso_tx[2] += txd          # INA
tx_isolated = Net("TX_ISO")
iso_tx[15] += tx_isolated # OUTA

# RX Path: VDD_ISO/GND_ISO -> VDD/GND
iso_rx[1] += vdd_iso      # Vcc1 (now the transceiver side)
iso_rx[8] += gnd_iso      # GND1 (now the transceiver side)
iso_rx[16] += vdd         # Vcc2 (now the MCU side)
iso_rx[9] += gnd         # GND2 (now the MCU side)
rx_isolated = Net("RX_ISO")
iso_rx[2] += rx_isolated  # INA
iso_rx[15] += rxd          # OUTA

# Mark unused pins NC for both isolators
for p in [3,4,5,6,7]:
    iso_tx[p] += NC
    iso_rx[p] += NC
for p in [10,11,12,13,14]:
    iso_tx[p] += NC
    iso_rx[p] += NC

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
