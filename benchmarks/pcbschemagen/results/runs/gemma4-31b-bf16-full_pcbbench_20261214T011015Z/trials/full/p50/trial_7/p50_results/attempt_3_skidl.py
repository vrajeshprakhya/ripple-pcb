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
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="2.2k")
vdd_5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += Net("BUCK_SW")
# Use a unique net for floating pins to avoid role conflicts in NC
u_buck[5] += Net("BUCK_EN_FLOAT")

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_5v
c_buck_out[2] += gnd

# --- MCU ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_5v 
mcu[23, 35, 47] += gnd     
mcu[8] += gnd              
mcu[9] += vdd_5v           
mcu[7] += vdd_5v           
mcu[44] += gnd             

# Handle unused MCU pins with unique nets to avoid ERC role conflicts
unused_mcu_pins = [1, 2, 3, 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for i, pin in enumerate(unused_mcu_pins):
    mcu[pin] += Net(f"MCU_FLOAT_{i}")

for p in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_5v
    c_dec[2] += gnd

# --- Half-Bridge Implementation ---
phases = ['A', 'B', 'C']
vsw_nets = {'A': vsw_a, 'B': vsw_b, 'C': vsw_c}
pwm_pins = {'A_H': 29, 'A_L': 30, 'B_H': 31, 'B_L': 32, 'C_H': 33, 'C_L': 34}

for ph in phases:
    for side in ['H', 'L']:
        iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
        iso[1] += vdd_5v
        iso[2] += gnd
        
        drv = Part("test", "UCC5390E", footprint="test:UCC5390E")
        drv[1] += vdd_5v 
        drv[4] += gnd     
        drv[5] += iso[7] 
        drv[7] += iso[6] 
        drv[8] += iso[5] 
        
        c_sec = C_0805(value="100nF")
        c_sec[1] += iso[7]
        c_sec[2] += iso[6]
        
        mcu[pwm_pins[ph + '_' + side]] += drv[2] 
        drv[3] += gnd 
        
        q = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
        rg = R_0805(value="10")
        drv[6] += rg[1]
        rg[2] += q[4] 
        drv[7] += q[3] 
        
        if side == 'H':
            q[1] += vin        
            q[2] += vsw_nets[ph] 
        else:
            q[1] += vsw_nets[ph] 
            
            rsense = R_0805(value="10m")
            q[2] += rsense[1]
            rsense[2] += gnd_pwr
            
            if ph in ['A', 'B']:
                ina = Part("test", "INA240A1", footprint="test:INA240A1")
                ina[6] += vdd_5v
                ina[2, 4] += gnd
                ina[8] += q[2]       
                ina[1] += rsense[2]  
                ina[7, 3] += gnd     
                if ph == 'A': mcu[10] += ina[5]
                if ph == 'B': mcu[11] += ina[5]
            else:
                q[2] += gnd_pwr

# Final decoupling for VIN
c_vin = C_0805(value="100uF")
c_vin[1] += vin
c_vin[2] += gnd_pwr

ERC()
