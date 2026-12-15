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

# --- Digital Isolator 1: Primary to Secondary (Commands) ---
iso_cmd = Part("test", "ISO7741", footprint="test:ISO7741")
iso_cmd[1] += vdd      # Vcc1
iso_cmd[8] += gnd      # GND1
iso_cmd[16] += vdd_sec # Vcc2
iso_cmd[9] += gnd_sec  # GND2

iso_cmd[2] += sclk      # INA -> OUTA
iso_cmd[3] += mosi      # INB -> OUTB
iso_cmd[4] += cs1       # INC -> OUTC
iso_cmd[5] += cs2       # IND -> OUTD
iso_cmd[6] += cs3       # INE -> OUTE
iso_cmd[7] += cs4       # INF -> OUTF

iso_cmd[15] += sclk_sec # OUTA
iso_cmd[14] += mosi_sec # OUTB
iso_cmd[13] += cs1_sec  # OUTC
iso_cmd[12] += cs2_sec  # OUTD
iso_cmd[11] += cs3_sec  # OUTE
iso_cmd[10] += cs4_sec  # OUTF

# --- Digital Isolator 2: Secondary to Primary (Data) ---
iso_data = Part("test", "ISO7741", footprint="test:ISO7741")
iso_data[1] += vdd      # Vcc1
iso_data[8] += gnd      # GND1
iso_data[16] += vdd_sec # Vcc2
iso_data[9] += gnd_sec  # GND2

# MISO Path: Secondary (Side 2) to Primary (Side 1)
# Note: ISO7741 is unidirectional. To go Sec -> Pri, 
# we treat Side 2 as the input side for this specific chip.
# However, the pinout is fixed: Side 1 (1-8) is Input, Side 2 (9-16) is Output.
# Therefore, we connect the secondary signals to Side 1 and primary to Side 2.
iso_data[2] += miso_sec # INA (Secondary)
iso_data[15] += miso    # OUTA (Primary)

# Mark all other pins on the MISO isolator as NC to fix ERC
iso_data[3] += NC       # INB
iso_data[4] += NC       # INC
iso_data[5] += NC       # IND
iso_data[6] += NC       # INE
iso_data[7] += NC       # INF
iso_data[14] += NC      # OUTB
iso_data[13] += NC      # OUTC
iso_data[12] += NC      # OUTD
iso_data[11] += NC      # OUTE
iso_data[10] += NC      # OUTF

# --- ADCs ---
adcs = []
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
    adcs.append(adc)

# --- Passives ---
# Decoupling for Power and Isolators
C_DECOUP = C_0805(value="100nF")
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd_sec
c2[2] += gnd_sec

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vdd_sec
c4[2] += gnd_sec

c_ref = C_0805(value="100nF")
c_ref[1] += vdd_sec
c_ref[2] += gnd_sec

# CS Pull-ups (Primary Side)
for cs_net in [cs1, cs2, cs3, cs4]:
    r_pu = R_0805(value="10k")
    r_pu[1] += vdd
    r_pu[2] += cs_net

# ADC Decoupling
for adc in adcs:
    c_adc = C_0805(value="100nF")
    c_adc[1] += vdd_sec
    c_adc[2] += gnd_sec

ERC()
