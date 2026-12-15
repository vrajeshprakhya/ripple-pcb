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
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3] += vdd      # +VIN
dcdc[1] += gnd      # -VIN
dcdc[8] += vdd_iso  # +VOUT
dcdc[7] += gnd_iso  # -VOUT
dcdc[14] += NC

ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso   # IN
ref[2] += vdd_iso   # OUT
ref[3] += gnd_iso   # GND
C_0805(value="100nF")[1] += vdd_iso
C_0805(value="100nF")[2] += gnd_iso

# --- Isolation Section ---
# ISO1: Primary -> Secondary (SCLK, MOSI, CS1-4)
iso1 = Part("test", "ISO7741", footprint="test:ISO7741")
iso1[1] += vdd
iso1[8] += gnd
iso1[16] += vdd_iso
iso1[9] += gnd_iso

iso1[2] += sclk_pri; iso1[15] += sclk_iso  # Ch A
iso1[3] += mosi_pri; iso1[14] += mosi_iso  # Ch B
iso1[4] += cs1_pri;  iso1[13] += cs1_iso   # Ch C
iso1[5] += cs2_pri;  iso1[12] += cs2_iso   # Ch D
iso1[6] += cs3_pri;  iso1[11] += cs3_iso   # Ch E
iso1[7] += cs4_pri;  iso1[10] += cs4_iso   # Ch F

# ISO2: Secondary -> Primary (MISO)
iso2 = Part("test", "ISO7741", footprint="test:ISO7741")
iso2[1] += vdd
iso2[8] += gnd
iso2[16] += vdd_iso
iso2[9] += gnd_iso

iso2[2] += miso_iso; iso2[15] += miso_pri  # Ch A: MISO return

# Mark all unused pins of ISO2 as NC
iso2[3] += NC; iso2[14] += NC  # Ch B
iso2[4] += NC; iso2[13] += NC  # Ch C
iso2[5] += NC; iso2[12] += NC  # Ch D
iso2[6] += NC; iso2[11] += NC  # Ch E
iso2[7] += NC; iso2[10] += NC  # Ch F

# Decoupling for isolators
C_0805(value="100nF")[1] += vdd
C_0805(value="100nF")[2] += gnd
C_0805(value="100nF")[1] += vdd_iso
C_0805(value="100nF")[2] += gnd_iso

# --- ADC Section ---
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
    
    # Decoupling
    C_0805(value="100nF")[1] += vdd_iso
    C_0805(value="100nF")[2] += gnd_iso
    
    # CS Pull-up
    rcs = R_0805(value="10k")
    rcs[1] += vdd_iso
    rcs[2] += cs_nets[i]

ERC()
