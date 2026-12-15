from skidl import *

# Nets - Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_pri = Net("SCLK")
mosi_pri = Net("MOSI")
cs1_pri = Net("CS1")
cs2_pri = Net("CS2")
cs3_pri = Net("CS3")
cs4_pri = Net("CS4")
miso_pri = Net("MISO")

# Nets - Isolated Side
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs1_iso = Net("CS1_ISO")
cs2_iso = Net("CS2_ISO")
cs3_iso = Net("CS3_ISO")
cs4_iso = Net("CS4_ISO")
miso_iso = Net("MISO_ISO")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Isolated Power Supply
iso_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_dcdc[3] += vdd      # +VIN
iso_dcdc[1] += gnd      # -VIN
iso_dcdc[8] += vdd_iso  # +VOUT
iso_dcdc[7] += gnd_iso  # -VOUT
iso_dcdc[14] += NC      # Fix: Explicitly mark NC pin

# Precision Reference (on isolated side)
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso
ref[2] += vdd_iso       # Reference output used as VDD for ADCs
ref[3] += gnd_iso
cref = C_0805(value="1uF")
cref[1] += ref[2]
cref[2] += gnd_iso

# Digital Isolators
# ISO1: Primary to Secondary (SCLK, MOSI, CS1, CS2, CS3, CS4)
iso1 = Part("test", "ISO7741", footprint="test:ISO7741")
iso1[1] += vdd
iso1[8] += gnd
iso1[16] += vdd_iso
iso1[9] += gnd_iso

iso1[2] += sclk_pri; iso1[15] += sclk_iso
iso1[3] += mosi_pri; iso1[14] += mosi_iso
iso1[4] += cs1_pri;  iso1[13] += cs1_iso
iso1[5] += cs2_pri;  iso1[12] += cs2_iso
iso1[6] += cs3_pri;  iso1[11] += cs3_iso
iso1[7] += cs4_pri;  iso1[10] += cs4_iso

# ISO2: Secondary to Primary (MISO)
iso2 = Part("test", "ISO7741", footprint="test:ISO7741")
iso2[1] += vdd
iso2[8] += gnd
iso2[16] += vdd_iso
iso2[9] += gnd_iso

iso2[2] += miso_iso; iso2[15] += miso_pri
# Mark all unused pins of ISO2 as NC
for pin in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    iso2[pin] += NC

# ADCs
adc_inputs = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
adc_cs = [cs1_iso, cs2_iso, cs3_iso, cs4_iso]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso  # DVDD
    adc[7] += vdd_iso  # AVDD
    adc[8] += gnd_iso  # GND
    adc[2] += sclk_iso # SCLK
    adc[4] += adc_cs[i] # CS
    adc[6] += adc_inputs[i] # AINP
    adc[5] += gnd_iso  # AINM
    adc[3] += miso_iso # SDO (Parallel MISO)
    
    # Decoupling for each ADC
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso

# Pull-ups for CS on primary side
for cs_net in [cs1_pri, cs2_pri, cs3_pri, cs4_pri]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

# Decoupling for Isolators
c_iso1_1 = C_0805(value="100nF")
c_iso1_1[1] += vdd
c_iso1_1[2] += gnd

c_iso1_2 = C_0805(value="100nF")
c_iso1_2[1] += vdd_iso
c_iso1_2[2] += gnd_iso

c_iso2_1 = C_0805(value="100nF")
c_iso2_1[1] += vdd
c_iso2_1[2] += gnd

c_iso2_2 = C_0805(value="100nF")
c_iso2_2[1] += vdd_iso
c_iso2_2[2] += gnd_iso

ERC()
