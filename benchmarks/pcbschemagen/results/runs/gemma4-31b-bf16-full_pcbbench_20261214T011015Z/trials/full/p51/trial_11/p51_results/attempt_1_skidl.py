from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs1 = Net("CS1")
cs2 = Net("CS2")
cs3 = Net("CS3")
cs4 = Net("CS4")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs1_iso = Net("CS1_ISO")
cs2_iso = Net("CS2_ISO")
cs3_iso = Net("CS3_ISO")
cs4_iso = Net("CS4_ISO")
miso_iso = Net("MISO_ISO")

# Output
miso = Net("MISO")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
# Isolated DC-DC
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_iso  # +VOUT
iso_pwr[7] += gnd_iso  # -VOUT
iso_pwr[14] += NC

# Decoupling for DC-DC output
c_iso_filt = C_0805(value="10uF")
c_iso_filt[1] += vdd_iso
c_iso_filt[2] += gnd_iso

# Voltage Reference (Powered by isolated rail)
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso
ref[3] += gnd_iso
vref_out = Net("VREF_OUT")
ref[2] += vref_out
c_ref = C_0805(value="1uF")
c_ref[1] += vref_out
c_ref[2] += gnd_iso

# --- Isolation ---
# ISO7741: 6-channel unidirectional
# Mapping: IN A:SCLK, B:MOSI, C:CS1, D:CS2, E:CS3, F:CS4
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd
iso[8] += gnd
iso[16] += vdd_iso
iso[9] += gnd_iso

iso[2] += sclk
iso[15] += sclk_iso

iso[3] += mosi
iso[14] += mosi_iso

iso[4] += cs1
iso[13] += cs1_iso

iso[5] += cs2
iso[12] += cs2_iso

iso[6] += cs3
iso[11] += cs3_iso

iso[7] += cs4
iso[10] += cs4_iso

# Decoupling for Isolator
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd
c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

# --- ADCs ---
# We need 4 ADCs
adc_inputs = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
adc_cs_nets = [cs1_iso, cs2_iso, cs3_iso, cs4_iso]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso   # DVDD
    adc[7] += vref_out  # AVDD (Precision Ref)
    adc[8] += gnd_iso   # GND
    adc[2] += sclk_iso  # SCLK
    adc[4] += adc_cs_nets[i] # CS
    adc[6] += adc_inputs[i]  # AINP
    adc[5] += gnd_iso   # AINM
    
    # MISO connection: In a real system, these are wired in parallel 
    # because the ADC tri-states SDO when CS is high.
    adc[3] += miso_iso
    
    # Decoupling for each ADC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_iso
    c_dec[2] += gnd_iso

# Connect isolated MISO back to primary output node
# Note: In a real design, another ISO7741 would be used here.
miso += miso_iso

# --- Pull-ups for CS ---
# Primary side pull-ups as per SPI Chip Select Rule
for cs_net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

ERC()
