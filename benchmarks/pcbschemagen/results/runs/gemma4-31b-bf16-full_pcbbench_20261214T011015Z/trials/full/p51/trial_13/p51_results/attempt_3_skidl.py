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
miso = Net("MISO")

# Secondary Side
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
cs1_sec = Net("CS1_SEC")
cs2_sec = Net("CS2_SEC")
cs3_sec = Net("CS3_SEC")
cs4_sec = Net("CS4_SEC")
miso_sec = Net("MISO_SEC")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Isolated Power ---
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_sec  # +VOUT
iso_pwr[7] += gnd_sec  # -VOUT
iso_pwr[14] += NC

# --- Voltage Reference (Secondary Side) ---
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_sec      # IN
ref[3] += gnd_sec      # GND
ref_out = Net("VREF")
ref[2] += ref_out

# --- Digital Isolators ---
# Isolator 1: Primary to Secondary (SCLK, MOSI, CS1-4)
iso_pri_sec = Part("test", "ISO7741", footprint="test:ISO7741")
iso_pri_sec[1] += vdd      # Vcc1
iso_pri_sec[8] += gnd      # GND1
iso_pri_sec[16] += vdd_sec # Vcc2
iso_pri_sec[9] += gnd_sec  # GND2

iso_pri_sec[2] += sclk     # INA -> OUTA
iso_pri_sec[15] += sclk_sec
iso_pri_sec[3] += mosi     # INB -> OUTB
iso_pri_sec[14] += mosi_sec
iso_pri_sec[4] += cs1      # INC -> OUTC
iso_pri_sec[13] += cs1_sec
iso_pri_sec[5] += cs2      # IND -> OUTD
iso_pri_sec[12] += cs2_sec
iso_pri_sec[6] += cs3      # INE -> OUTE
iso_pri_sec[11] += cs3_sec
iso_pri_sec[7] += cs4      # INF -> OUTF
iso_pri_sec[10] += cs4_sec

# Isolator 2: Secondary to Primary (MISO)
iso_sec_pri = Part("test", "ISO7741", footprint="test:ISO7741")
iso_sec_pri[1] += vdd      # Vcc1
iso_sec_pri[8] += gnd      # GND1
iso_sec_pri[16] += vdd_sec # Vcc2
iso_sec_pri[9] += gnd_sec  # GND2

iso_sec_pri[2] += miso_sec # INA -> OUTA
iso_sec_pri[15] += miso

# Mark unused pins of the second isolator as NC
iso_sec_pri[3] += NC # INB
iso_sec_pri[4] += NC # INC
iso_sec_pri[5] += NC # IND
iso_sec_pri[6] += NC # INE
iso_sec_pri[7] += NC # INF
iso_sec_pri[14] += NC # OUTB
iso_sec_pri[13] += NC # OUTC
iso_sec_pri[12] += NC # OUTD
iso_sec_pri[11] += NC # OUTE
iso_sec_pri[10] += NC # OUTF

# --- ADCs ---
ain_nets = [Net("AIN1"), Net("AIN2"), Net("AIN3"), Net("AIN4")]
cs_sec_nets = [cs1_sec, cs2_sec, cs3_sec, cs4_sec]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_sec    # DVDD
    adc[7] += vdd_sec    # AVDD
    adc[8] += gnd_sec    # GND
    adc[2] += sclk_sec   # SCLK
    adc[3] += miso_sec   # SDO
    adc[4] += cs_sec_nets[i] # CS
    adc[5] += gnd_sec    # AINM
    adc[6] += ain_nets[i] # AINP
    
    # Decoupling for each ADC
    c_adc = C_0805(value="100nF")
    c_adc[1] += vdd_sec
    c_adc[2] += gnd_sec

# --- Global Decoupling ---
# DC-DC Primary
c_pwr_p = C_0805(value="100nF")
c_pwr_p[1] += vdd
c_pwr_p[2] += gnd

# DC-DC Secondary
c_pwr_s = C_0805(value="100nF")
c_pwr_s[1] += vdd_sec
c_pwr_s[2] += gnd_sec

# Reference
c_ref = C_0805(value="100nF")
c_ref[1] += vdd_sec
c_ref[2] += gnd_sec

# Isolator 1
c_iso1_p = C_0805(value="100nF")
c_iso1_p[1] += vdd
c_iso1_p[2] += gnd
c_iso1_s = C_0805(value="100nF")
c_iso1_s[1] += vdd_sec
c_iso1_s[2] += gnd_sec

# Isolator 2
c_iso2_p = C_0805(value="100nF")
c_iso2_p[1] += vdd
c_iso2_p[2] += gnd
c_iso2_s = C_0805(value="100nF")
c_iso2_s[1] += vdd_sec
c_iso2_s[2] += gnd_sec

# --- CS Pull-ups (Primary Side) ---
for cs_net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

ERC()
