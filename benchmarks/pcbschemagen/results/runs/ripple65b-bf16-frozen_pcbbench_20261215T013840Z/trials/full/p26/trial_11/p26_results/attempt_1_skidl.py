from skidl import *

# --- Nets ---
vdd      = Net("VDD")
gnd      = Net("GND")
temp_adc = Net("TEMP_ADC")
vdiv     = Net("VDIV")

# --- Passive templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Divider: VDD -> r1 -> vdiv -> r2 (NTC) -> GND ---
r1 = R_0805(value="10k")   # pull-up resistor
r2 = R_0805(value="10k")   # NTC thermistor (modeled as resistor)

vdd  += r1[1]
r1[2] += vdiv
vdiv += r2[1]
r2[2] += gnd

# --- RC low-pass filter: vdiv -> r3 -> temp_adc, c1 to GND ---
r3 = R_0805(value="1k")    # series isolation / filter resistor
c1 = C_0805(value="100nF") # filter capacitor

vdiv    += r3[1]
r3[2]   += temp_adc
temp_adc += c1[1]
c1[2]   += gnd

ERC()
