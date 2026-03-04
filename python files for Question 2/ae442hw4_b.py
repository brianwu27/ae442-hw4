import math

g0 = 9.80665

# Known masses (from part a)
mp1 = 325823      # kg  first stage propellant (per segment)
m1_dry = 14730    # kg  first stage dry mass

mp2 = 39584.9       
m2_dry = 3000     # kg  second stage dry mass

m1_wet = mp1 + m1_dry
m2_wet = mp2 + m2_dry

# Isp values
Isp1_SL = 266
Isp1_vac = 304
Isp2_vac = 340

Isp_eff = (1/3)*Isp1_SL + (2/3)*Isp1_vac

# Stage 0 burn setup
t0 = (2/3) * 155.5

T1 = 5000e3
mdot_stage0 = T1 / (g0 * Isp_eff)

burned0 = mdot_stage0 * t0


# Payload guess 
payload_t = 30.9279
payload = payload_t * 1000

# Stage 0
m0 = 3*m1_wet + m2_wet + payload
m1 = m0 - 3*burned0

dv0 = g0 * Isp_eff * math.log(m0/m1)

# After cross-flow + strap-on separation
m_after_sep = m1_wet + m2_wet + payload

# Stage 1 (core)
m_stage1_start = m_after_sep
m_stage1_end = m_stage1_start - mp1

dv1 = g0 * Isp1_vac * math.log(m_stage1_start/m_stage1_end)

# Stage 2
m_stage2_start = m2_wet + payload
m_stage2_end = m2_dry + payload

dv2 = g0 * Isp2_vac * math.log(m_stage2_start/m_stage2_end)

# Total
dv_total = dv0 + dv1 + dv2

print("Payload:", payload_t, "t")
print("Stage0 dv:", dv0)
print("Stage1 dv:", dv1)
print("Stage2 dv:", dv2)
print("Total dv:", dv_total)
print("Target dv: 9150")
print("Error:", dv_total - 9150)