from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")

# Isolated Nets
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
canh = Net("CANH")
canl = Net("CANL")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Primary Side Components ---
# Isolated DC-DC Converter
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[3] += vdd        # +VIN
u_dcdc[1] += gnd        # -VIN
u_dcdc[8] += vdd_sec    # +VOUT
u_dcdc[7] += gnd_sec    # -VOUT
u_dcdc[14] += NC        # NC pin

# Digital Isolator
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd         # Vcc1
u_iso[8] += gnd         # GND1
u_iso[16] += vdd_sec    # Vcc2
u_iso[9] += gnd_sec     # GND2

# Signal routing through isolator
# Channel A: TX (Primary -> Secondary)
u_iso[2] += txd         # INA
u_iso[15] += Net("TXD_ISO") # OUTA

# Channel B: RX (Secondary -> Primary)
u_iso[3] += Net("RXD_ISO") # INB
u_iso[14] += rxd        # OUTB

# Mark unused isolator pins NC
u_iso[4] += NC          # INC
u_iso[5] += NC          # IND
u_iso[6] += NC          # INE
u_iso[7] += NC          # INF
u_iso[13] += NC        # OUTC
u_iso[12] += NC        # OUTD
u_iso[11] += NC        # OUTE
u_iso[10] += NC        # OUTF

# --- Secondary Side Components ---
# CAN Transceiver
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_sec     # VCC
u_can[2] += gnd_sec     # GND
u_can[1] += Net("TXD_ISO") # D (Input from isolator)
u_can[4] += Net("RXD_ISO") # R (Output to isolator)
u_can[8] += gnd_sec     # RS (High speed mode)
u_can[7] += canh        # CANH
u_can[6] += canl        # CANL
u_can[5] += NC          # VREF (unused)

# --- Decoupling Capacitors ---
# Primary side ISO7741
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

# Secondary side ISO7741
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_sec
c_dec2[2] += gnd_sec

# Secondary side CAN Transceiver
c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_sec
c_dec3[2] += gnd_sec

ERC()
