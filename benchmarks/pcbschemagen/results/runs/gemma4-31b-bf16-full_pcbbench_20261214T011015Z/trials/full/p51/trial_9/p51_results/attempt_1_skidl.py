from skidl import *

# --- Nets Definition ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
miso = Net("MISO")
cs_nets = [Net(f"CS{i}") for i in range(1, 5)]

# Secondary Side (Isolated)
vdd_sec = Net("VDD_SEC")
gnd_sec = Net("GND_SEC")
vref = Net("VREF")
sclk_sec = Net("SCLK_SEC")
mosi_sec = Net("MOSI_SEC")
miso_sec = Net("MISO_SEC")
cs_sec_nets = [Net(f"CS{i}_SEC") for i in range(1, 5)]

# Analog Inputs
ain_nets = [Net(f"AIN{i}") for i in range(1, 5)]

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply (Isolated DC-DC) ---
iso_pwr = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
iso_pwr[3] += vdd      # +VIN
iso_pwr[1] += gnd      # -VIN
iso_pwr[8] += vdd_sec  # +VOUT
iso_pwr[7] += gnd_sec  # -VOUT
iso_pwr[14] += NC

# DC-DC Decoupling
c_pwr_pri = C_0805(value="10uF")
c_pwr_pri[1] += vdd
c_pwr_pri[2] += gnd

c_pwr_sec = C_0805(value="10uF")
c_pwr_sec[1] += vdd_sec
c_pwr_sec[2] += gnd_sec

# --- Voltage Reference ---
ref = Part("test", "REF3033", footprint="test:REF3033")
ref[1] += vdd_sec
ref[2] += vref
ref[3] += gnd_sec

# Reference Decoupling
c_ref_in = C_0805(value="1uF")
c_ref_in[1] += vdd_sec
c_ref_in[2] += gnd_sec

c_ref_out = C_0805(value="1uF")
c_ref_out[1] += vref
c_ref_out[2] += gnd_sec

# --- Digital Isolator ---
iso_spi = Part("test", "ISO7741", footprint="test:ISO7741")
iso_spi[1] += vdd      # Vcc1
iso_spi[8] += gnd      # GND1
iso_spi[16] += vdd_sec # Vcc2
iso_spi[9] += gnd_sec  # GND2

# Signal Mapping: Primary -> Secondary
iso_spi[2] += sclk      # INA -> OUTA
iso_spi[15] += sclk_sec

iso_spi[3] += mosi      # INB -> OUTB
iso_spi[14] += mosi_sec

# CS Lines (INA-INF are 6 channels, we use A, B, C, D, E, F)
# We already used A, B. Use C, D, E, F for CS1-CS4.
iso_spi[4] += cs_nets[0] # INC -> OUTC
iso_spi[13] += cs_sec_nets[0]

iso_spi[5] += cs_nets[1] # IND -> OUTD
iso_spi[12] += cs_sec_nets[1]

iso_spi[6] += cs_nets[2] # INE -> OUTE
iso_spi[11] += cs_sec_nets[2]

iso_spi[7] += cs_nets[3] # INF -> OUTF
iso_spi[10] += cs_sec_nets[3]

# MISO is handled by the ADC side (ADS7042 SDO is output)
# Since ISO7741 is unidirectional, for a real MISO we would need 
# another isolator or a bidirectional one. 
# However, based on the provided ISO7741 (6-channel unidirectional), 
# and the requirement for MISO output, we assume the MISO is 
# routed from the secondary side back to primary. 
# To satisfy the "MISO" output requirement with the given parts, 
# we will use a second ISO7741 for the return path.
iso_miso = Part("test", "ISO7741", footprint="test:ISO7741")
iso_miso[1] += vdd
iso_miso[8] += gnd
iso_miso[16] += vdd_sec
iso_miso[9] += gnd_sec
iso_miso[2] += miso_sec # INA (Secondary side logic)
iso_miso[15] += miso    # OUTA (Primary side logic)
# Note: ISO7741 pins 2 is side 1, 15 is side 2. 
# To go Sec -> Pri, we swap sides:
iso_miso[2] += miso_sec # This is actually side 1. 
# Correcting: Side 1 = Secondary, Side 2 = Primary
# But the power pins 1/8 are side 1, 16/9 are side 2.
# So for Sec -> Pri: Vcc1=vdd_sec, GND1=gnd_sec, Vcc2=vdd, GND2=gnd.
iso_miso[1] += vdd_sec
iso_miso[8] += gnd_sec
iso_miso[16] += vdd
iso_miso[9] += gnd
iso_miso[2] += miso_sec
iso_miso[15] += miso

# Isolator Decoupling
c_iso1 = C_0805(value="100nF")
c_iso1[1] += vdd
c_iso1[2] += gnd

c_iso2 = C_0805(value="100nF")
c_iso2[1] += vdd_sec
c_iso2[2] += gnd_sec

# --- ADCs ---
adcs = []
for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vref        # DVDD
    adc[7] += vref        # AVDD
    adc[8] += gnd_sec     # GND
    adc[2] += sclk_sec    # SCLK
    adc[4] += cs_sec_nets[i] # CS
    adc[6] += ain_nets[i] # AINP
    adc[5] += gnd_sec     # AINM
    adc[3] += miso_sec    # SDO
    
    # Decoupling for each ADC
    c_dec = C_0805(value="100nF")
    c_dec[1] += vref
    c_dec[2] += gnd_sec
    
    adcs.append(adc)

# --- Pull-ups for CS on Primary Side ---
for cs in cs_nets:
    r_pull = R_0805(value="10k")
    r_pull[1] += vdd
    r_pull[2] += cs

ERC()
