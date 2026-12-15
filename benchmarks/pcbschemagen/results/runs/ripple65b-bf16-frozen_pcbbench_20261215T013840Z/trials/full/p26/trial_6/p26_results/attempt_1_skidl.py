from skidl import *

# --- Nets ---
vdd      = Net("VDD")
gnd      = Net("GND")
temp_adc = Net("TEMP_ADC")
therm    = Net("THERM")   # thermistor divider tap

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Pull-up resistor: VDD -> THERM ---
r1 = R_0805(value="10k")
r1[1] += vdd
r1[2] += therm

# --- NTC thermistor (10k @ 25C): THERM -> GND ---
ntc = R_0805(value="10k")
ntc[1] += therm
ntc[2] += gnd

# --- Series resistor for RC filter: THERM -> TEMP_ADC ---
r2 = R_0805(value="10k")
r2[1] += therm
r2[2] += temp_adc

# --- Filter capacitor: TEMP_ADC -> GND ---
c1 = C_0805(value="100nF")
c1[1] += temp_adc
c1[2] += gnd

ERC()
