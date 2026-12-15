from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd = Net("GND")
gnd_sense = Net("GND_SENSE") # Dedicated net to resolve role conflict
vdd_3v3 = Net("VDD_3V3")
pwm_a_hi = Net("PWM_A_HI")
pwm_a_lo = Net("PWM_A_LO")
pwm_b_hi = Net("PWM_B_HI")
pwm_b_lo = Net("PWM_B_LO")
pwm_c_hi = Net("PWM_C_HI")
pwm_c_lo = Net("PWM_C_LO")
can_txd = Net("CAN_TXD")
can_rxd = Net("CAN_RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")
vbus_400 = Net("VBUS_400")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Ground Bridge ---
# Connect GND_SENSE to GND via a 0 ohm resistor to satisfy role constraints
r_gnd_bridge = R_0805(value="0")
r_gnd_bridge[1] += gnd
r_gnd_bridge[2] += gnd_sense

# --- Auxiliary Power (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd
u_buck[5] += Net("NC_BUCK_EN")
c_vin_dec = C_0805(value="10uF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd

l_buck = L_0805(value="4.7uH")
u_buck[2] += l_buck[1]
l_buck[2] += vdd_3v3
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
vdd_3v3 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

# --- MCU (STM32F103C8T6) ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47] += gnd
mcu[9] += vdd_3v3
mcu[8] += gnd
mcu[44] += gnd 
mcu[7] += vdd_3v3 
mcu[26] += can_txd 
mcu[25] += can_rxd 
mcu[29] += pwm_a_hi 
mcu[30] += pwm_a_lo 
mcu[31] += pwm_b_hi 
mcu[32] += pwm_b_lo 
mcu[33] += pwm_c_hi 
mcu[10] += pwm_c_lo 

unused_mcu = [1, 2, 3, 4, 5, 6, 14, 15, 16, 17, 18, 19, 20, 21, 22, 27, 28, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

c_mcu1 = C_0805(value="100nF")
c_mcu1[1] += vdd_3v3
c_mcu1[2] += gnd

# --- CAN Transceiver (SN65HVD230) ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd 
u_can[1] += can_txd
u_can[4] += can_rxd
u_can[7] += can_h
u_can[6] += can_l
u_can[5] += NC 
c_can = C_0805(value="100nF")
c_can[1] += vdd_3v3
c_can[2] += gnd

# --- Inverter Phase Logic ---
phases = [
    {"hi": pwm_a_hi, "lo": pwm_a_lo, "out": vsw_a, "name": "A"},
    {"hi": pwm_b_hi, "lo": pwm_b_lo, "out": vsw_b, "name": "B"},
    {"hi": pwm_c_hi, "lo": pwm_c_lo, "out": vsw_c, "name": "C"},
]

for p in phases:
    # High Side
    gnd_sec_hi = Net(f"GND_SEC_{p['name']}_HI")
    vdd_sec_hi = Net(f"VDD_SEC_{p['name']}_HI")
    vee_sec_hi = Net(f"VEE_SEC_{p['name']}_HI")
    
    dcdc_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc_hi[1] += vin
    dcdc_hi[2] += gnd
    dcdc_hi[7] += vdd_sec_hi
    dcdc_hi[6] += gnd_sec_hi
    dcdc_hi[5] += vee_sec_hi
    c_pri_hi = C_0805(value="100nF")
    c_pri_hi[1] += vin
    c_pri_hi[2] += gnd
    
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_hi[1] += vdd_3v3
    drv_hi[4] += gnd
    drv_hi[2] += p['hi']
    drv_hi[3] += gnd
    drv_hi[5] += vdd_sec_hi
    drv_hi[7] += gnd_sec_hi
    drv_hi[8] += vee_sec_hi
    
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_hi = R_0805(value="10")
    drv_hi[6] += rg_hi[1]
    rg_hi[2] += q_hi[4]
    q_hi[1] += vbus_400
    q_hi[2] += p['out']
    q_hi[3] += gnd_sec_hi
    drv_hi[7] += q_hi[3]
    
    # Low Side
    gnd_sec_lo = Net(f"GND_SEC_{p['name']}_LO")
    vdd_sec_lo = Net(f"VDD_SEC_{p['name']}_LO")
    vee_sec_lo = Net(f"VEE_SEC_{p['name']}_LO")
    
    dcdc_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc_lo[1] += vin
    dcdc_lo[2] += gnd
    dcdc_lo[7] += vdd_sec_lo
    dcdc_lo[6] += gnd_sec_lo
    dcdc_lo[5] += vee_sec_lo
    c_pri_lo = C_0805(value="100nF")
    c_pri_lo[1] += vin
    c_pri_lo[2] += gnd
    
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo[1] += vdd_3v3
    drv_lo[4] += gnd
    drv_lo[2] += p['lo']
    drv_lo[3] += gnd
    drv_lo[5] += vdd_sec_lo
    drv_lo[7] += gnd_sec_lo
    drv_lo[8] += vee_sec_lo
    
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    rg_lo = R_0805(value="10")
    drv_lo[6] += rg_lo[1]
    rg_lo[2] += q_lo[4]
    q_lo[1] += p['out']
    q_lo[2] += gnd_sense # Connect low side source to sense ground
    q_lo[3] += gnd_sec_lo
    drv_lo[7] += q_lo[3]
    
    c_hi = C_0805(value="100nF")
    c_hi[1] += vdd_sec_hi
    c_hi[2] += gnd_sec_hi
    c_lo = C_0805(value="100nF")
    c_lo[1] += vdd_sec_lo
    c_lo[2] += gnd_sec_lo

# --- Current Sensing ---
adc_pins = [mcu[11], mcu[12], mcu[13]]
for i, p in enumerate(phases):
    u_ina = Part("test", "INA240A1", footprint="test:INA240A1")
    u_ina[6] += vdd_3v3
    u_ina[2, 4] += gnd
    u_ina[7, 3] += gnd
    u_ina[5] += adc_pins[i]
    
    r_shunt = R_0805(value="0.01")
    u_ina[8] += r_shunt[1]
    r_shunt[2] += gnd_sense
    u_ina[1] += gnd_sense # sense_minus connects to GND_SENSE
    
    c_ina = C_0805(value="100nF")
    c_ina[1] += vdd_3v3
    c_ina[2] += gnd

ERC()
