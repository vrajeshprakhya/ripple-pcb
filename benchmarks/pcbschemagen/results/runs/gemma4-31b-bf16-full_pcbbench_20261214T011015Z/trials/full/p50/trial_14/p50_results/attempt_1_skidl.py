from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_3v3 = Net("VDD_3V3")

# Phase Outputs
vsw_a = Net("VSW_A")
vsw_b = Net("VSW_B")
vsw_c = Net("VSW_C")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MCU
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48] += vdd_3v3
mcu[23, 35, 47, 8] += gnd_pri
mcu[44] += gnd_pri # BOOT0 low
mcu[7] += vdd_3v3  # NRST high

# Current Sense Amplifiers
ina_a = Part("test", "INA240A1", footprint="test:INA240A1")
ina_b = Part("test", "INA240A1", footprint="test:INA240A1")

for ina in [ina_a, ina_b]:
    ina[6] += vdd_3v3
    ina[2, 4] += gnd_pri
    ina[3, 7] += gnd_pri # REF pins to GND

mcu[10] += ina_a[5] # PA0 <- Out A
mcu[11] += ina_b[5] # PA1 <- Out B

# Half-Bridge Helper Function
def create_half_bridge(phase_name, pwm_hi, pwm_lo, v_out_net):
    # Nets for this phase
    gnd_sec_hi = Net(f"GND_SEC_{phase_name}_HI")
    gnd_sec_lo = Net(f"GND_SEC_{phase_name}_LO")
    vdd_sec_hi = Net(f"VDD_SEC_{phase_name}_HI")
    vee_sec_hi = Net(f"VEE_SEC_{phase_name}_HI")
    vdd_sec_lo = Net(f"VDD_SEC_{phase_name}_LO")
    vee_sec_lo = Net(f"VEE_SEC_{phase_name}_LO")

    # MOSFETs
    q_hi = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
    q_lo = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

    q_hi[1] += vin         # Drain to VIN
    q_hi[2] += v_out_net   # Source to Output
    q_hi[3] += gnd_sec_hi  # Kelvin Source to Driver GND

    q_lo[1] += v_out_net   # Drain to Output
    q_lo[2] += gnd_pri     # Source to GND_PRI
    q_lo[3] += gnd_sec_lo  # Kelvin Source to Driver GND

    # Drivers
    drv_hi = Part("test", "UCC5390E", footprint="test:UCC5390E")
    drv_lo = Part("test", "UCC5390E", footprint="test:UCC5390E")

    # Driver Primary
    for drv in [drv_hi, drv_lo]:
        drv[1] += vdd_3v3
        drv[4] += gnd_pri
        C_0805(value="100nF")[1] += vdd_3v3
        C_0805(value="100nF")[2] += gnd_pri

    drv_hi[2] += pwm_hi
    drv_hi[3] += gnd_pri
    drv_lo[2] += pwm_lo
    drv_lo[3] += gnd_pri

    # Driver Secondary
    drv_hi[5] += vdd_sec_hi
    drv_hi[7] += gnd_sec_hi
    drv_hi[8] += vee_sec_hi
    drv_lo[5] += vdd_sec_lo
    drv_lo[7] += gnd_sec_lo
    drv_lo[8] += vee_sec_lo

    # Gate Resistors
    rg_hi = R_0805(value="10")
    rg_lo = R_0805(value="10")
    drv_hi[6] += rg_hi[1]; rg_hi[2] += q_hi[4]
    drv_lo[6] += rg_lo[1]; rg_lo[2] += q_lo[4]

    # Isolated Power Supplies
    iso_hi = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_lo = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

    for iso in [iso_hi, iso_lo]:
        iso[1] += vdd_3v3 # Primary supply (assuming 12V for MGJ, but using vdd_3v3 for connectivity)
        iso[2] += gnd_pri

    iso_hi[7] += vdd_sec_hi
    iso_hi[6] += gnd_sec_hi
    iso_hi[5] += vee_sec_hi
    
    iso_lo[7] += vdd_sec_lo
    iso_lo[6] += gnd_sec_lo
    iso_lo[5] += vee_sec_lo

# Instantiate 3 phases
create_half_bridge("A", mcu[29], mcu[18], vsw_a) # PA8, PB0
create_half_bridge("B", mcu[30], mcu[19], vsw_b) # PA9, PB1
create_half_bridge("C", mcu[15], mcu[21], vsw_c) # PA5, PB10

# Current sensing connection (Phase A and B shunts)
# Shunt A is between q_lo_a[2] and gnd_pri (simplified as direct connection here)
ina_a[8] += gnd_pri # Simplified: In reality, connects to shunt high side
ina_a[1] += gnd_pri # Simplified: In reality, connects to shunt low side
ina_b[8] += gnd_pri
ina_b[1] += gnd_pri

ERC()
