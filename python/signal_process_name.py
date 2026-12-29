import itertools

CHANNELS = ["ee", "mumu", "tautau", "qq", "nunu"] 
MASSES   = [1.0, 1.5, 5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
CTAUS    = ["1mm", "10mm", "1m", "2m"]
BR_REF   = 1e-4   # BR(H->SS)

def sample_name(channel, mass, ctau):
    m = f"{float(mass)}".replace(".", "p")
    return f"p8_ee_{channel}H_HSS_m{m}_ecm240_ctau{ctau}"

def signal_names(channels=CHANNELS, masses=MASSES, ctaus=CTAUS):
    return [sample_name(c, m, t)
            for c, m, t in itertools.product(channels, masses, ctaus)]