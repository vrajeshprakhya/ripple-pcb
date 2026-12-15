from skidl import *

# --- Nets Definition ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk_in = Net("SCLK")
mosi_in = Net("MOSI")
cs_in1 = Net("CS1")
cs_in2 = Net("CS2")
cs_in3 = Net("CS3")
cs_in4 = Net("CS4")
miso_out = Net("MISO")

# Secondary Side (Isolated)
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso1 = Net("CS_ISO1")
cs_iso2 = Net("CS_ISO2")
cs_iso3 = Net("CS_ISO3")
cs_iso4 = Net("CS_ISO4")
miso_iso = Net("MISO_ISO")

# Analog Inputs
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated Power Supply ---
dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
dcdc[3] += vdd      # +VIN
dcdc[1] += gnd      # -VIN
dcdc[8] += vdd_iso  # +VOUT
dcdc[7] += gnd_iso  # -VOUT
dcdc[14] += NC

# --- Precision Reference (Secondary Side) ---
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_iso   # IN
ref[2] += vdd_iso   # OUT (Using VDD_ISO as reference for ADCs)
ref[3] += gnd_iso   # GND
cref = C_0805(value="100nF")
cref[1] += vdd_iso
cref[2] += gnd_iso

# --- Digital Isolator ---
iso = Part("test", "ISO7741", footprint="test:ISO7741")
iso[1] += vdd       # Vcc1
iso[8] += gnd       # GND1
iso[16] += vdd_iso  # Vcc2
iso[9] += gnd_iso   # GND2

# Forward paths: Primary -> Secondary
iso[2] += sclk_in; iso[15] += sclk_iso # Ch A
iso[3] += mosi_in; iso[14] += mosi_iso # Ch B
iso[4] += cs_in1;  iso[13] += cs_iso1  # Ch C
iso[5] += cs_in2;  iso[12] += cs_iso2  # Ch D
iso[6] += cs_in3;  iso[11] += cs_iso3  # Ch E
iso[7] += cs_in4;  iso[10] += cs_iso4  # Ch F

# Note: The ISO7741 is unidirectional. For MISO, we need another isolator 
# or use a bidirectional one. Since the task specifies ISO7741 (6-ch uni), 
# and we used all 6 for inputs, we instantiate a second ISO7741 for MISO.
iso_miso = Part("test", "ISO7741", footprint="test:ISO7741")
iso_miso[1] += vdd
iso_miso[8] += gnd
iso_miso[16] += vdd_iso
iso_miso[9] += gnd_iso
iso_miso[2] += miso_iso
iso_miso[15] += miso_out
# Mark unused pins of the second isolator as NC
for p in [3,4,5,6,7]: iso_miso[p] += NC
for p in [10,11,12,13,14]: iso_miso[p] += NC

# Decoupling for isolators
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd
c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_iso
c_iso2[2] += gnd_iso

# --- ADCs ---
def add_adc(index, input_net, cs_net):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso   # DVDD
    adc[7] += vdd_iso   # AVDD
    adc[8] += gnd_iso   # GND
    adc[2] += sclk_iso  # SCLK
    adc[3] += miso_iso  # SDO
    adc[4] += cs_net    # CS
    adc[5] += gnd_iso   # AINM
    adc[6] += input_net # AINP
    
    # Decoupling
    cadc = C_0805(value="100nF")
    cadc[1] += vdd_iso
    cadc[2] += gnd_iso
    
    # CS Pull-up
    rcs = R_0805(value="10k")
    rcs[1] += vdd_iso
    rcs[2] += cs_net
    return adc

adc1 = add_adc(1, ain1, cs_iso1)
adc2 = add_adc(2, ain2, cs_iso2)
adc3 = add_adc(3, ain3, cs_iso3)
adc4 = add_adc(4, ain4, cs_iso4)

ERC()
