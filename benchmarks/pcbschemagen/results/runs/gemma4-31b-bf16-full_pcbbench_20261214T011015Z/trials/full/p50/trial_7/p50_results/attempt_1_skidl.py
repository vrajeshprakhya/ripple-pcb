from skidl import *

# Nets
vin = Net("VIN")
gnd = Net("GND")
gnd_pwr = Net("GND_PWR")
vdd_5v = Net("VDD_5V")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- Power Stage: Buck Regulator ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[2] += Net("BUCK_SW")
# Simple feedback for 5V
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
# Boot cap
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += Net("BUCK_SW")
u_buck[5] += NC # EN floating

# Decoupling for Buck
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_5v
c_buck_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_5v # VDD_1, 2, 3 (Note: typically 3.3V, using 5V for simplified buck here or assuming internal LDO)
mcu[23, 35, 47] += gnd     # VSS_1, 2, 3
mcu[8] += gnd              # VSSA
mcu[9] += vdd_5v           # VDDA
mcu[7] += vdd_5v           # NRST pullup
mcu[44] += gnd             # BOOT0
mcu[1] += NC               # VBAT

# MCU Decoupling
for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_5v
    c_dec[2] += gnd

# --- Half-Bridge Implementation ---
phases = ['A', 'B', 'C']
vsw_nets = {'A': vsw_a, 'B': vsw_b, 'C': vsw_c}
pwm_pins = {'A_H': 29, 'A_L': 30, 'B_H': 31, 'B_L': 32, 'C_H': 33, 'C_L': 34} # Example pins

for ph in phases:
    # Isolated Power for this phase (High and Low)
    # We use 2 DC-DCs per phase to provide isolated rails for H and L drivers
    for side in ['H', 'L']:
        iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso[1] += vdd_5v
        iso[2] += gnd
        
        # Driver
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_5v # Primary VCC1
        drv[4] += gnd     # Primary GND1
        
        # Secondary Power
        drv[5] += iso[7] # VCC2 <- +VOUT
        drv[7] += iso[6] # GND2 <- 0V
        drv[8] += iso[5] # VEE2 <- -VOUT
        
        # Decoupling for Driver Secondary
        c_sec = C_0805(value="100nF")
        c_sec[1] += iso[7]
        c_sec[2] += iso[6]
        
        # MCU to Driver
        mcu[pwm_pins[ph + '_' + side]] += drv[2] # IN+
        drv[3] += gnd # IN-
        
        # Driver to MOSFET
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        rg = R_0805(value="10")
        drv[6] += rg[1]
        rg[2] += q[4] # Gate
        
        # Kelvin Source Connection
        drv[7] += q[3] # GND2 -> KS
        
        # Power Connections
        if side == 'H':
            q[1] += vin        # Drain
            q[2] += vsw_nets[ph] # Source
        else:
            q[1] += vsw_nets[ph] # Drain
            q[2] += gnd_pwr    # Source
            
            # Current Sensing for Low Side
            rsense = R_0805(value="10m")
            q[2] += rsense[1]
            rsense[2] += gnd_pwr
            
            # INA240 Current Sense Amp
            ina = Part("test", "INA240A1", footprint="test:INA240A1")
            ina[6] += vdd_5v
            ina[2, 4] += gnd
            ina[8] += q[2]       # IN+ (at MOSFET source)
            ina[1] += rsense[2]  # IN- (after shunt)
            ina[7, 3] += gnd     # REF pins
            # Output to MCU ADC (PA0, PA1)
            if ph == 'A': mcu[10] += ina[5]
            if ph == 'B': mcu[11] += ina[5]

# Final decoupling for VIN
c_vin = C_0805(value="100uF")
c_vin[1] += vin
c_vin[2] += gnd_pwr

ERC()
