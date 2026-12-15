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
cref_dec = C_0805(value="100nF")
cref_dec[1] += vdd_iso
cref_dec[2] += gnd_iso

# --- Isolation Section ---
# Forward Path: Primary -> Secondary
iso_fwd = Part("test", "ISO7741", footprint="test:ISO7741")
iso_fwd[1] += vdd
iso_fwd[8] += gnd
iso_fwd[16] += vdd_iso
iso_fwd[9] += gnd_iso

iso_fwd[2] += sclk_pri; iso_fwd[15] += sclk_iso  # Ch A
iso_fwd[3] += mosi_pri; iso_fwd[14] += mosi_iso  # Ch B
iso_fwd[4] += cs1_pri;  iso_fwd[13] += cs1_iso   # Ch C
iso_fwd[5] += cs2_pri;  iso_fwd[12] += cs2_iso   # Ch D
iso_fwd[6] += cs3_pri;  iso_fwd[11] += cs3_iso   # Ch E
iso_fwd[7] += cs4_pri;  iso_fwd[10] += cs4_iso   # Ch F

# Return Path: Secondary -> Primary
iso_ret = Part("test", "ISO7741", footprint="test:ISO7741")
iso_ret[1] += vdd
iso_ret[8] += gnd
iso_ret[16] += vdd_iso
iso_ret[9] += gnd_iso

iso_ret[2] += miso_iso; iso_ret[15] += miso_pri  # Ch A used for MISO

# Mark all unused pins on the return isolator as NC to satisfy ERC
# Inputs: 3,4,5,6,7 | Outputs: 10,11,12,13,14
for pin in [3, 4, 5, 6, 7, 10, 11, 12, 13, 14]:
    iso_ret[pin] += NC

# Decoupling for isolators
ciso1 = C_0805(value="100nF")
ciso1[1] += vdd
ciso1[2] += gnd
ciso2 = C_0805(value="100nF")
ciso2[1] += vdd_iso
ciso2[2] += gnd_iso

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
    
    # Decoupling for each ADC
    cadc = C_0805(value="100nF")
    cadc[1] += vdd_iso
    cadc[2] += gnd_iso
    
    # CS Pull-up
    rcs = R_0805(value="10k")
    rcs[1] += vdd_iso
    rcs[2] += cs_nets[i]

ERC()
