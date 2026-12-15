from skidl import *

# Nets
vdd     = Net("VDD")
gnd     = Net("GND")
txd     = Net("TXD")
rxd     = Net("RXD")
canh    = Net("CANH")
canl    = Net("CANL")
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
iso = Part("test", "ISO7741", footprint="test:ISO7741")
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
dc  = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")

# ISO7741 connections
iso[1] += vdd          # Vcc1
iso[8] += gnd          # GND1
iso[16] += vdd_sec     # Vcc2
iso[9] += gnd_sec      # GND2
iso[2] += txd          # INA <- host TXD
iso[15] += can[1]      # OUTA -> CAN transceiver D
iso[3] += can[4]       # INB <- CAN transceiver R
iso[14] += rxd         # OUTB -> host RXD

# Unused ISO7741 pins -> NC
iso[4] += NC
iso[5] += NC
iso[6] += NC
iso[7] += NC
iso[10] += NC
iso[11] += NC
iso[12] += NC
iso[13] += NC

# SN65HVD230 connections
can[2] += gnd_sec      # GND
can[3] += vdd_sec      # VCC
can[8] += gnd_sec      # RS -> high-speed mode
can[5] += NC           # VREF unused
can[6] += canl         # CANL
can[7] += canh         # CANH

# NXE1S0303MC connections
dc[3] += vdd           # +VIN
dc[1] += gnd           # -VIN
dc[8] += vdd_sec       # +VOUT
dc[7] += gnd_sec       # -VOUT
dc[14] += NC           # NC

# 100nF decoupling capacitors for every IC
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vdd
c_iso_pri[2] += gnd

c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

c_can = C_0805(value="100nF")
c_can[1] += vdd_sec
c_can[2] += gnd_sec

c_dc_pri = C_0805(value="100nF")
c_dc_pri[1] += vdd
c_dc_pri[2] += gnd

c_dc_sec = C_0805(value="100nF")
c_dc_sec[1] += vdd_sec
c_dc_sec[2] += gnd_sec

ERC()
