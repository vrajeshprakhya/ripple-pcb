from skidl import *

# --- Nets ---
# Primary Side
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")

# Secondary (Isolated) Side
vdd_iso = Net("VDD_ISO")
gnd_iso = Net("GND_ISO")
sclk_iso = Net("SCLK_ISO")
mosi_iso = Net("MOSI_ISO")
cs_iso = Net("CS_ISO")
miso_iso = Net("MISO_ISO")

# Analog Inputs
ain1 = Net("AIN1")
ain2 = Net("AIN2")
ain3 = Net("AIN3")
ain4 = Net("AIN4")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Supply ---
# Isolated DC-DC
u_dcdc = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u_dcdc[3] += vdd      # +VIN
u_dcdc[1] += gnd      # -VIN
u_dcdc[8] += vdd_iso  # +VOUT
u_dcdc[7] += gnd_iso  # -VOUT
u_dcdc[14] += NC

# Precision Reference (on isolated side)
u_ref = Part("test", "REF3033", footprint="test:REF3033")
u_ref[1] += vdd_iso   # IN
u_ref[2] += vdd_iso   # OUT (Reference for ADCs)
u_ref[3] += gnd_iso   # GND

# --- Isolation ---
u_iso = Part("test", "ISO7741", footprint="test:ISO7741")
u_iso[1] += vdd       # Vcc1
u_iso[8] += gnd       # GND1
u_iso[16] += vdd_iso  # Vcc2
u_iso[9] += gnd_iso   # GND2

# Signal Mapping
u_iso[2] += sclk      # INA -> OUTA (SCLK)
u_iso[15] += sclk_iso

u_iso[3] += mosi      # INB -> OUTB (MOSI)
u_iso[14] += mosi_iso

u_iso[4] += cs        # INC -> OUTC (CS)
u_iso[13] += cs_iso

u_iso[5] += miso_iso  # IND -> OUTD (MISO)
u_iso[12] += miso

# Fix ERC: Mark unused isolator pins as NC
u_iso[6] += NC        # INE
u_iso[7] += NC        # INF
u_iso[10] += NC       # OUTF
u_iso[11] += NC       # OUTE

# --- ADCs ---
adc_list = []
inputs = [ain1, ain2, ain3, ain4]

for i in range(4):
    adc = Part("test", "ADS7042", footprint="test:ADS7042")
    adc[1] += vdd_iso  # DVDD
    adc[7] += vdd_iso  # AVDD
    adc[8] += gnd_iso  # GND
    adc[2] += sclk_iso # SCLK
    adc[4] += cs_iso   # CS
    adc[3] += miso_iso # SDO
    adc[5] += gnd_iso  # AINM
    adc[6] += inputs[i] # AINP
    adc_list.append(adc)

# --- Passives ---
# CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# Decoupling Capacitors
c_vdd_pri = C_0805(value="100nF")
c_vdd_pri[1] += vdd
c_vdd_pri[2] += gnd

c_vdd_iso = C_0805(value="100nF")
c_vdd_iso[1] += vdd_iso
c_vdd_iso[2] += gnd_iso

# Decoupling for each ADC
for adc in adc_list:
    c_adc = C_0805(value="100nF")
    c_adc[1] += vdd_iso
    c_adc[2] += gnd_iso

# Reference stability
c_ref = C_0805(value="1uF")
c_ref[1] += vdd_iso
c_ref[2] += gnd_iso

ERC()
