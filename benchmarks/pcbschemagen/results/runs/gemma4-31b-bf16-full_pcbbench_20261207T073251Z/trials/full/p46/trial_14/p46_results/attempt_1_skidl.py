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

# --- Isolated Power Supply ---
# NXE1S0303MC: [1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC]
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd
iso_pwr[1] += gnd
iso_pwr[8] += vdd_iso
iso_pwr[7] += gnd_iso
iso_pwr[14] += NC

# Decoupling for DC-DC
c_pri_pwr = C_0805(value="10uF")
c_pri_pwr[1] += vdd
c_pri_pwr[2] += gnd

c_sec_pwr = C_0805(value="10uF")
c_sec_pwr[1] += vdd_iso
c_sec_pwr[2] += gnd_iso

# --- Digital Isolator ---
# ISO7741: [1:Vcc1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF, 8:GND1, 
#           9:GND2, 10:OUTF, 11:OUTE, 12:OUTD, 13:OUTC, 14:OUTB, 15:OUTA, 16:Vcc2]
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd
u_iso[8] += gnd
u_iso[16] += vdd_iso
u_iso[9] += gnd_iso

# Signal Mapping: TXD (Pri -> Sec)
u_iso[2] += txd_in    # INA
# Signal Mapping: RXD (Sec -> Pri)
u_iso[14] += rxd_out   # OUTB

# Unused pins
u_iso[3] += None # Will be connected to transceiver RX
u_iso[4] += NC
u_iso[5] += NC
u_iso[6] += NC
u_iso[7] += NC
u_iso[10] += NC
u_iso[11] += NC
u_iso[12] += NC
u_iso[13] += NC
u_iso[15] += None # Will be connected to transceiver TX

# Decoupling for Isolator
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

# --- CAN Transceiver ---
# SN65HVD230: [1:D, 2:GND, 3:VCC, 4:R, 5:VREF, 6:CANL, 7:CANH, 8:RS]
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_iso
u_can[2] += gnd_iso
u_can[8] += gnd_iso    # RS to GND for high-speed mode

# Connect Isolator to Transceiver
u_iso[15] += u_can[1]  # ISO OUTA -> CAN TXD
u_can[4] += u_iso[3]   # CAN RXD -> ISO INB

# CAN Bus Outputs
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC         # VREF unused

# Decoupling for Transceiver
c_can = C_0805(value="100nF")
c_can[1] += vdd_iso
c_can[2] += gnd_iso

ERC()
