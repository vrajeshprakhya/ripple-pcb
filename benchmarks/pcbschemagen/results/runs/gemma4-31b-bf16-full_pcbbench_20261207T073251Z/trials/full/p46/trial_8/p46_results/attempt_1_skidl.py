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
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated Power Supply ---
# NXE1S0303MC: 1: -VIN, 3: +VIN, 7: -VOUT, 8: +VOUT, 14: NC
iso_dc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_dc[3] += vdd
iso_dc[1] += gnd
iso_dc[8] += vdd_iso
iso_dc[7] += gnd_iso
iso_dc[14] += NC

# --- Digital Isolator ---
# ISO7741: 1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 
# 9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_iso
u_iso[9] += gnd_iso

# Signal Routing
u_iso[2] += txd         # INA (Pri) <- TXD
u_iso[15] += Net("ISO_TX") # OUTA (Sec) -> Transceiver TXD
u_iso[3] += Net("ISO_RX")  # INB (Pri) <- Transceiver RXD
u_iso[14] += rxd        # OUTB (Sec) -> RXD

# Mark unused channels NC
u_iso[4] += NC  # INC
u_iso[5] += NC  # IND
u_iso[6] += NC  # INE
u_iso[7] += NC  # INF
u_iso[10] += NC # OUTF
u_iso[11] += NC # OUTE
u_iso[12] += NC # OUTD
u_iso[13] += NC # OUTC

# --- CAN Transceiver ---
# SN65HVD230: 1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso
u_can[2] += gnd_iso
u_can[1] += Net("ISO_TX") # D (TXD input)
u_can[4] += Net("ISO_RX") # R (RXD output)
u_can[6] += canl
u_can[7] += canh
u_can[8] += gnd_iso       # RS to GND for high-speed
u_can[5] += NC            # VREF unused

# --- Decoupling Capacitors ---
# ISO7741 Side 1
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ISO7741 Side 2
c2 = C_0805(value="100nF")
c2[1] += vdd_iso
c2[2] += gnd_iso

# SN65HVD230
c3 = C_0805(value="100nF")
c3[1] += vdd_iso
c3[2] += gnd_iso

ERC()
