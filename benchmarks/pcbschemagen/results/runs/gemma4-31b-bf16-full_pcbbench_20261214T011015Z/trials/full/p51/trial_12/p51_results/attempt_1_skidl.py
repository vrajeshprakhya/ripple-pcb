from skidl import *

# --- Nets ---
# Primary Domain
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in = Net("CS")
miso_out = Net("MISO")

# Secondary Domain
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
cs_sec = Net("CS_SEC")
miso_sec = Net("MISO_SEC")

# Analog Inputs
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated Power Supply ---
# NXE1S0303MC: 1: -VIN, 3: +VIN, 7: -VOUT, 8: +VOUT, 14: NC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[1] += gnd
iso_pwr[3] += vdd
iso_pwr[7] += gnd_sec
iso_pwr[8] += vdd_sec
iso_pwr[14] += NC

# --- Voltage Reference ---
# REF3033: 1: IN, 2: OUT, 3: GND
ref1 = Part("test", "REF3033", footprint="test:REF3033")
ref1[1] += vdd_sec
ref1[2] += vdd_sec # Reference output tied to VDD_SEC for ADC range
ref1[3] += gnd_sec

# --- Digital Isolator ---
# ISO7741: 1: Vcc1, 8: GND1, 16: Vcc2, 9: GND2
# Channels: 2->15 (A), 3->14 (B), 4->13 (C), 5->12 (D), 6->11 (E), 7->10 (F)
iso_sig = Part("test", "ISO7741", footprint="test:ISO7741")
iso_sig[1] += vdd
iso_sig[8] += gnd
iso_sig[16] += vdd_sec
iso_sig[9] += gnd_sec

# Signal Mapping
iso_sig[2] += sclk_in    # INA -> OUTA
iso_sig[15] += sclk_sec
iso_sig[3] += mosi_in    # INB -> OUTB
iso_sig[14] += mosi_sec
iso_sig[4] += cs_in      # INC -> OUTC
iso_sig[13] += cs_sec
iso_sig[5] += miso_sec   # IND -> OUTD (MISO from secondary)
iso_sig[12] += miso_out

# Unused channels
iso_sig[6] += NC
iso_sig[11] += NC
iso_sig[7] += NC
iso_sig[10] += NC

# --- ADCs ---
# ADS7042: 1:DVDD, 2:SCLK, 3:SDO, 4:CS, 5:AINM, 6:AINP, 7:AVDD, 8:GND
def add_adc(name, input_net):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec
    adc[7] += vdd_sec
    adc[8] += gnd_sec
    adc[2] += sclk_sec
    adc[3] += miso_sec
    adc[4] += cs_sec
    adc[5] += gnd_sec
    adc[6] += input_net
    # Decoupling
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_sec
    c_dec[2] += gnd_sec
    return adc

adc1 = add_adc("adc1", ain1)
adc2 = add_adc("adc2", ain2)
adc3 = add_adc("adc3", ain3)
adc4 = add_adc("adc4", ain4)

# --- Passives & Decoupling ---
# CS Pull-up (Primary side)
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs_in

# Decoupling for Isolator
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# Decoupling for Reference
c_ref = C_0805(value="100nF")
c_ref[1] += vdd_sec
c_ref[2] += gnd_sec

ERC()
