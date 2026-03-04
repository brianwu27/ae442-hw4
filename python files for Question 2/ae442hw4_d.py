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

# Payload guess
payload_t = 28.3705
payload = payload_t * 1000


# Stage 0: all three boosters burn
m0 = 3*m1_wet + m2_wet + payload

# all three boosters burn their propellant
m1 = m0 - 3*mp1

dv0 = g0 * Isp_eff * math.log(m0/m1)

# First stage separation
m_after_sep = m1 - 3*m1_dry

# Stage 1: second stage burn
m_stage2_start = m_after_sep
m_stage2_end = m2_dry + payload

dv1 = g0 * Isp2_vac * math.log(m_stage2_start/m_stage2_end)

# Total
dv_total = dv0 + dv1

print("Payload:", payload_t, "t")
print("Stage0 dv:", dv0)
print("Stage1 dv:", dv1)
print("Total dv:", dv_total)
print("Target dv: 9150")
print("Error:", dv_total - 9150)