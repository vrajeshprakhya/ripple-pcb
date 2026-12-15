from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in_1 = Net("CS1")
cs_in_2 = Net("CS2")
cs_in_3 = Net("CS3")
cs_in_4 = Net("CS4")
miso_out = Net("MISO")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso_1 = Net("CS_ISO1")
cs_iso_2 = Net("CS_ISO2")
cs_iso_3 = Net("CS_ISO3")
cs_iso_4 = Net("CS_ISO4")
miso_iso = Net("MISO_ISO")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Section ---
# Isolated DC-DC
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3] += vdd      # +VIN
dcdc[1] += gnd      # -VIN
dcdc[8] += vdd_iso  # +VOUT
dcdc[7] += gnd_iso  # -VOUT
dcdc[14] += NC

# Voltage Reference
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso
ref[3] += gnd_iso
ref_out = Net("VREF")
ref[2] += ref_out

# Decoupling for DC-DC and Ref
c_iso_bulk = C_0805(value="10uF")
c_iso_bulk[1] += vdd_iso
c_iso_bulk[2] += gnd_iso

c_ref_dec = C_0805(value="100nF")
c_ref_dec[1] += vdd_iso
c_ref_dec[2] += gnd_iso

# --- Isolation Section ---
# ISO7741: 6-channel unidirectional
# We use one for SCLK, MOSI, CS1, CS2, CS3, CS4
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd       # Vcc1
iso[8] += gnd       # GND1
iso[16] += vdd_iso  # Vcc2
iso[9] += gnd_iso   # GND2

iso[2] += sclk_in    # INA -> OUTA
iso[15] += sclk_iso

iso[3] += mosi_in    # INB -> OUTB
iso[14] += mosi_iso

iso[4] += cs_in_1    # INC -> OUTC
iso[13] += cs_iso_1

iso[5] += cs_in_2    # IND -> OUTD
iso[12] += cs_iso_2

iso[6] += cs_in_3    # INE -> OUTE
iso[11] += cs_iso_3

iso[7] += cs_in_4    # INF -> OUTF
iso[10] += cs_iso_4

# For MISO, since ISO7741 is unidirectional and we used all 6 channels,
# we instantiate a second isolator for the return path (MISO)
iso_ret = Part("test", "ISO7741", footprint="test:ISO7741")
iso_ret[1] += vdd
iso_ret[8] += gnd
iso_ret[16] += vdd_iso
iso_ret[9] += gnd_iso
iso_ret[2] += miso_iso # INA
iso_ret[15] += miso_out # OUTA
# Mark unused return channels NC
for pin in [3,4,5,6,7]: iso_ret[pin] += NC
for pin in [10,11,12,13,14]: iso_ret[pin] += NC

# Decoupling for isolators
c_iso1_dec = C_0805(value="100nF")
c_iso1_dec[1] += vdd
c_iso1_dec[2] += gnd

c_iso2_dec = C_0805(value="100nF")
c_iso2_dec[1] += vdd_iso
c_iso2_dec[2] += gnd_iso

# --- ADC Section ---
# Create 4 ADCs
adcs = []
ain_nets = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
cs_iso_nets = [cs_iso_1, cs_iso_2, cs_iso_3, cs_iso_4]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso    # DVDD
    adc[7] += ref_out    # AVDD (Precision Ref)
    adc[8] += gnd_iso    # GND
    adc[2] += sclk_iso   # SCLK
    adc[4] += cs_iso_nets[i] # CS
    adc[6] += ain_nets[i]    # AINP
    adc[5] += gnd_iso    # AINM (Single ended)
    adc[3] += miso_iso   # SDO (Shared MISO)
    
    # Decoupling for each ADC
    cd = C_0805(value="100nF")
    cd[1] += vdd_iso
    cd[2] += gnd_iso
    
    adcs.append(adc)

# --- Pull-ups for CS ---
cs_in_nets = [cs_in_1, cs_in_2, cs_in_3, cs_in_4]
for cs_net in cs_in_nets:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

ERC()
