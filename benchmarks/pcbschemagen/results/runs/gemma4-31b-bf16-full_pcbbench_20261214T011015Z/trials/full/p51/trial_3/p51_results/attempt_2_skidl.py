from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_pri = Net("SCLK")
mosi_pri = Net("MOSI")
cs1_pri = Net("CS1")
cs2_pri = Net("CS2")
cs3_pri = Net("CS3")
cs4_pri = Net("CS4")
miso_pri = Net("MISO")

# Isolated Side
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs1_iso = Net("CS1_ISO")
cs2_iso = Net("CS2_ISO")
cs3_iso = Net("CS3_ISO")
cs4_iso = Net("CS4_ISO")
miso_iso = Net("MISO_ISO")

# Analog Inputs
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
# Isolated DC-DC: NXE1S0303MC
# Pins: 1:-VIN, 3:+VIN, 7:-VOUT, 8:+VOUT, 14:NC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[1] += gnd
iso_pwr[3] += vdd
iso_pwr[7] += gnd_iso
iso_pwr[8] += vdd_iso
iso_pwr[14] += NC

# Precision Reference: REF3033
# Pins: 1:IN, 2:OUT, 3:GND
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_iso
ref1[2] += vdd_iso 
ref1[3] += gnd_iso

# --- Digital Isolation ---
# ISO7741: 6-channel unidirectional
# Side 1 (Pri): 1:Vcc1, 8:GND1, 2:INA, 3:INB, 4:INC, 5:IND, 6:INE, 7:INF
# Side 2 (Sec): 16:Vcc2, 9:GND2, 15:OUTA, 14:OUTB, 13:OUTC, 12:OUTD, 11:OUTE, 10:OUTF
iso_sig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_sig[1] += vdd
iso_sig[8] += gnd
iso_sig[16] += vdd_iso
iso_sig[9] += gnd_iso

# Signal Mapping
iso_sig[2] += sclk_pri
iso_sig[15] += sclk_iso
iso_sig[3] += mosi_pri
iso_sig[14] += mosi_iso
iso_sig[4] += cs1_pri
iso_sig[13] += cs1_iso
iso_sig[5] += cs2_pri
iso_sig[12] += cs2_iso
iso_sig[6] += cs3_pri
iso_sig[11] += cs3_iso
iso_sig[7] += cs4_pri
iso_sig[10] += cs4_iso

# MISO return path
miso_pri += miso_iso 

# --- ADCs ---
# ADS7042: 1:DVDD, 2:SCLK, 3:SDO, 4:CS, 5:AINM, 6:AINP, 7:AVDD, 8:GND
adcs = []
inputs = [ain1, ain2, ain3, ain4]
cs_nets = [cs1_iso, cs2_iso, cs3_iso, cs4_iso]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso
    adc[2] += sclk_iso
    adc[3] += miso_iso
    adc[4] += cs_nets[i]
    adc[5] += gnd_iso
    adc[6] += inputs[i]
    adc[7] += vdd_iso
    adc[8] += gnd_iso
    adcs.append(adc)

# --- Passives ---
# Decoupling for ADCs
for adc in adcs:
    c_adc = C_0805(value="100nF")
    c_adc[1] += vdd_iso
    c_adc[2] += gnd_iso

# Decoupling for Isolator
c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vdd
c_iso_pri[2] += gnd

c_iso_sec = C_0805(value="100nF")
c_iso_sec[1] += vdd_iso
c_iso_sec[2] += gnd_iso

# Decoupling for Reference
c_ref = C_0805(value="100nF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

# CS Pull-ups (Primary side)
cs_pri_nets = [cs1_pri, cs2_pri, cs3_pri, cs4_pri]
for cs_net in cs_pri_nets:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

ERC()
