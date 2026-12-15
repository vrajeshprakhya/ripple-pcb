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

# --- Power Section ---
# Isolated DC-DC Converter
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3] += vdd      # +VIN
dcdc[1] += gnd      # -VIN
dcdc[8] += vdd_iso  # +VOUT
dcdc[7] += gnd_iso  # -VOUT
dcdc[14] += NC

# Precision Reference (Isolated Side)
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso   # IN
ref[2] += vdd_iso   # OUT (Reference voltage for ADCs)
ref[3] += gnd_iso   # GND
cref_dec = C_0805(value="100nF")
cref_dec[1] += vdd_iso
cref_dec[2] += gnd_iso

# --- Isolation Section ---
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd       # Vcc1
iso[8] += gnd       # GND1
iso[16] += vdd_iso  # Vcc2
iso[9] += gnd_iso   # GND2

# Signal mapping: Primary -> Secondary
iso[2] += sclk_pri; iso[15] += sclk_iso  # Channel A
iso[3] += mosi_pri; iso[14] += mosi_iso  # Channel B
iso[4] += cs1_pri;  iso[13] += cs1_iso   # Channel C
iso[5] += cs2_pri;  iso[12] += cs2_iso   # Channel D
iso[6] += cs3_pri;  iso[11] += cs3_iso   # Channel E
iso[7] += cs4_pri;  iso[10] += cs4_iso   # Channel F

# Note: The ISO7741 is unidirectional. For MISO (Secondary -> Primary), 
# we would typically need another isolator or a bidirectional one. 
# Given the provided ISO7741 (unidirectional), we will assume 
# a second ISO7741 instance for the MISO return path.
iso_ret = Part("test", "ISO7741", footprint="test:ISO7741")
iso_ret[1] += vdd
iso_ret[8] += gnd
iso_ret[16] += vdd_iso
iso_ret[9] += gnd_iso
iso_ret[2] += miso_iso
iso_ret[15] += miso_pri

# Decoupling for isolators
ciso1 = C_0805(value="100nF")
ciso1[1] += vdd
ciso1[2] += gnd
ciso2 = C_0805(value="100nF")
ciso2[1] += vdd_iso
ciso2[2] += gnd_iso

# --- ADC Section ---
adcs = []
cs_nets = [cs1_iso, cs2_iso, cs3_iso, cs4_iso]
ain_nets = [ain1, ain2, ain3, ain4]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso    # DVDD
    adc[7] += vdd_iso    # AVDD
    adc[8] += gnd_iso    # GND
    adc[2] += sclk_iso   # SCLK
    adc[3] += miso_iso   # SDO
    adc[4] += cs_nets[i] # CS
    adc[5] += gnd_iso    # AINM
    adc[6] += ain_nets[i]# AINP
    
    # Decoupling for each ADC
    cadc = C_0805(value="100nF")
    cadc[1] += vdd_iso
    cadc[2] += gnd_iso
    
    # CS Pull-up
    rcs = R_0805(value="10k")
    rcs[1] += vdd_iso
    rcs[2] += cs_nets[i]
    
    adcs.append(adc)

ERC()
