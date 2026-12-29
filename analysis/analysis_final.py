import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python"))
from signal_process_name import sample_name, signal_names, CHANNELS, MASSES, CTAUS

#Input directory where the files produced at the stage1 level are
inputDir  = "/ceph/salshamaily/hss4K_FCCee/all_samples"

#Output directory where the files produced at the final-selection level are
outputDir = "/ceph/salshamaily/hss4K_FCCee/analysis/final_output/122026"

#Integrated luminosity for scaling number of events (required only if setting doScale to true)
intLumi = 10.8e6 #pb^-1

#Scale event yields by intLumi and cross section (optional)
# if scaling, both the number of events in the table and in the histograms will be scaled
doScale = True

#Save event yields in a table (optional)
saveTabular = True

#produces ROOT TTrees, default is False
doTree = False

# list of processes
processList = {
	### SIGNAL ###
	##############
    **{name: {} for name in signal_names()},
    
    ### BACKGROUND ###
    ##################
	"p8_ee_WW_ecm240":	{},
	"p8_ee_Zqq_ecm240":	{},
	"p8_ee_ZZ_ecm240":	{},
	
	"wzp6_ee_tautau_ecm240":		{},
	"wzp6_ee_mumu_ecm240":			{},
	"wzp6_ee_ee_Mee_30_150_ecm240":	{},

    "wzp6_ee_tautauH_Htautau_ecm240":	{},
    "wzp6_ee_tautauH_Hbb_ecm240":		{},
    "wzp6_ee_tautauH_Hcc_ecm240":		{},
    "wzp6_ee_tautauH_Hss_ecm240":		{},
    "wzp6_ee_tautauH_Hgg_ecm240":		{},
    "wzp6_ee_tautauH_HWW_ecm240":		{},
    "wzp6_ee_tautauH_HZZ_ecm240":		{},

    "wzp6_egamma_eZ_Zmumu_ecm240":	{},
    "wzp6_egamma_eZ_Zee_ecm240":	{},
    "wzp6_gammae_eZ_Zmumu_ecm240":	{},
    "wzp6_gammae_eZ_Zee_ecm240":	{},

    "wzp6_gaga_tautau_60_ecm240":	{},
    "wzp6_gaga_mumu_60_ecm240":		{},
    "wzp6_gaga_ee_60_ecm240":		{},

    "wzp6_ee_nuenueZ_ecm240":		{},
    "wzp6_ee_nunuH_Htautau_ecm240":	{},
    "wzp6_ee_nunuH_Hbb_ecm240":		{},
    "wzp6_ee_nunuH_Hcc_ecm240":		{},
    "wzp6_ee_nunuH_Hss_ecm240":		{},
    "wzp6_ee_nunuH_Hgg_ecm240":		{},
    "wzp6_ee_nunuH_HWW_ecm240":		{},
    "wzp6_ee_nunuH_HZZ_ecm240":		{},

    "wzp6_ee_eeH_Htautau_ecm240":	{},
    "wzp6_ee_eeH_Hbb_ecm240":		{},
    "wzp6_ee_eeH_Hcc_ecm240":		{},
    "wzp6_ee_eeH_Hss_ecm240":		{},
    "wzp6_ee_eeH_Hgg_ecm240":		{},
    "wzp6_ee_eeH_HWW_ecm240":		{},
    "wzp6_ee_eeH_HZZ_ecm240":		{},

    "wzp6_ee_mumuH_Htautau_ecm240":	{},
    "wzp6_ee_mumuH_Hbb_ecm240":		{},
    "wzp6_ee_mumuH_Hcc_ecm240":		{},
    "wzp6_ee_mumuH_Hss_ecm240":		{},
    "wzp6_ee_mumuH_Hgg_ecm240":		{},
    "wzp6_ee_mumuH_HWW_ecm240":		{},
    "wzp6_ee_mumuH_HZZ_ecm240":		{},

    "wzp6_ee_bbH_Htautau_ecm240":	{},
    "wzp6_ee_bbH_Hbb_ecm240":		{},
    "wzp6_ee_bbH_Hcc_ecm240":		{},
    "wzp6_ee_bbH_Hss_ecm240":		{},
    "wzp6_ee_bbH_Hgg_ecm240":		{},
    "wzp6_ee_bbH_HWW_ecm240":		{},
    "wzp6_ee_bbH_HZZ_ecm240":		{},

    "wzp6_ee_ccH_Htautau_ecm240":	{},
    "wzp6_ee_ccH_Hbb_ecm240":		{},
    "wzp6_ee_ccH_Hcc_ecm240":		{},
    "wzp6_ee_ccH_Hss_ecm240":		{},
    "wzp6_ee_ccH_Hgg_ecm240":		{},
    "wzp6_ee_ccH_HWW_ecm240":		{},
    "wzp6_ee_ccH_HZZ_ecm240":		{},

    "wzp6_ee_ssH_Htautau_ecm240":	{},
    "wzp6_ee_ssH_Hbb_ecm240":		{},
    "wzp6_ee_ssH_Hcc_ecm240":		{},
    "wzp6_ee_ssH_Hss_ecm240":		{},
    "wzp6_ee_ssH_Hgg_ecm240":		{},
    "wzp6_ee_ssH_HWW_ecm240":		{},
    "wzp6_ee_ssH_HZZ_ecm240":		{},

    "wzp6_ee_qqH_Htautau_ecm240":	{},
    "wzp6_ee_qqH_Hbb_ecm240":		{},
    "wzp6_ee_qqH_Hcc_ecm240":		{},
    "wzp6_ee_qqH_Hss_ecm240":		{},
    "wzp6_ee_qqH_Hgg_ecm240":		{},
    "wzp6_ee_qqH_HWW_ecm240":		{},
    "wzp6_ee_qqH_HZZ_ecm240":		{},
}

#Dictionary for prettier names of processes (optional)
# change them if you want but they don't do anything
processLabels = {}

#Link to the dictonary that contains all the cross section information, etc
procDict = "FCCee_procDict_winter2023_IDEA.json"

#Add provate samples as it is not an offical process
SIGMA_ZH	= 0.201868   # in pb from FCC p8_ee_ZH_ecm240
BR_Z 		= {
    "ee": 0.033632, "mumu": 0.033662, "tautau": 0.033696,
    "qq": 0.69911, "nunu": 0.20000,
}
ZH_XSEC = {ch: SIGMA_ZH * br for ch, br in BR_Z.items()}
BR_HSS = 1.0

procDictAdd = {
    sample_name(ch, m, t): {
        "numberOfEvents": 500000, "sumOfWeights": 500000,
        "crossSection": ZH_XSEC[ch] * BR_HSS, # in pb
        "kfactor": 1.0, "matchingEfficiency": 1.0,
    }
    for ch in CHANNELS for m in MASSES for t in CTAUS
}

#Dictionary of the list of cuts. The key is the name of the selection that will be added to the output file
cutList = {"sel_all": "is_ll || is_nunu || is_qq || is_tautau"}
for c in ["ll", "nunu", "qq", "tautau"]:
    cutList[f"sel_{c}"] = f"is_{c}"
cutList.update({f"{k}_mH": f"({v}) && RecoHiggs_mass>120" for k, v in list(cutList.items())})
cutLabels = {k: k for k in cutList}

# log10 of displacements so lifetimes fit one plot
defineList = {
	"log10_RecoScalar0_Lxyz":	"log10(RecoScalar0_Lxyz)",
	"log10_RecoScalar1_Lxyz":	"log10(RecoScalar1_Lxyz)",
	"log10_RecoKplus_absD0":	"log10(RecoKplusTrack_absD0)",
	"log10_RecoKplus_absZ0":	"log10(RecoKplusTrack_absZ0)",
}

#Dictionary for the ouput variable/hitograms.
histoList = {
 
	# MC k+
	"n_GenKplus":			{"name":"n_GenKplus",			"title":"Number of MC K^{#pm};N;Events",                                                                    "bin":50,	"xmin":0,		"xmax":10},
	"GenKplus_e":			{"name":"GenKplus_e",			"title":"E of MC K^{#pm};E [GeV];Events",                                                                   "bin":50,	"xmin":0,		"xmax":100},
	"GenKplus_mass":		{"name":"GenKplus_mass",		"title":"m of MC K^{#pm};m [GeV];Events",                                                                   "bin":50,	"xmin":0,		"xmax":1},
	"GenKplus_pt":			{"name":"GenKplus_pt",			"title":"p_{T} of MC K^{#pm};p_{T} [GeV];Events",                                                           "bin":50,	"xmin":0,		"xmax":110},
	"GenKplus_p":			{"name":"GenKplus_p",			"title":"p of MC K^{#pm};p [GeV];Events",	                                                                "bin":50,	"xmin":0,		"xmax":100},
	"GenKplus_px":			{"name":"GenKplus_px", 			"title":"p_{x} of MC K^{#pm};p_{x} [GeV];Events",                                                           "bin":100,	"xmin":-120,	"xmax":120},
	"GenKplus_py":			{"name":"GenKplus_py", 			"title":"p_{y} of MC K^{#pm};p_{y} [GeV];Events",                                                           "bin":100,	"xmin":-120,	"xmax":120},
	"GenKplus_pz":			{"name":"GenKplus_pz", 			"title":"p_{z} of MC K^{#pm};p_{z} [GeV];Events",                                                           "bin":100,	"xmin":-120,	"xmax":120},
	"GenKplus_eta":			{"name":"GenKplus_eta",			"title":"#eta of MC K^{#pm};#eta;Events",                                                                   "bin":50,	"xmin":-4,		"xmax":4},
	"GenKplus_theta":		{"name":"GenKplus_theta",		"title":"#theta of MC K^{#pm};#theta;Events",                                                               "bin":50,	"xmin":0,		"xmax":4},
	"GenKplus_phi":			{"name":"GenKplus_phi",			"title":"#phi of MC K^{#pm};#phi;Events",                                                                   "bin":50,	"xmin":-4,		"xmax":4},
	"GenKplus_charge":		{"name":"GenKplus_charge",		"title":"Charge q of MC K^{#pm};q;Events",                                                                  "bin":3,	"xmin":-1.5,	"xmax":1.5},
	"GenKplus_vertex_x":	{"name":"GenKplus_vertex_x",	"title":"x coordinate of the MC K^{#pm} vertex;x [mm];Events",                                              "bin":100,	"xmin":-2000,	"xmax":2000},
	"GenKplus_vertex_y":	{"name":"GenKplus_vertex_y",	"title":"y coordinate of the MC K^{#pm} vertex;y [mm];Events",                                              "bin":100,	"xmin":-2000,	"xmax":2000},
	"GenKplus_vertex_z":	{"name":"GenKplus_vertex_z",	"title":"z coordinate of the MC K^{#pm} vertex;z [mm];Events",                                              "bin":100,	"xmin":-2000,	"xmax":2000},
	"GenIP_Lxyz":			{"name":"GenIP_Lxyz",			"title":"Displacement L_{xyz} between the MC K^{#pm} vertex and the MC lepton vertex;L_{xyz} [mm];Events",  "bin":200,	"xmin":0,		"xmax":2000},
 
	# MC gamma
	"n_FSGenPhoton":		{"name":"n_FSGenPhoton",		"title":"Number of MC photons;N;Events",            "bin":100,	"xmin":0,		"xmax":100},
	"FSGenPhoton_e":		{"name":"FSGenPhoton_e",		"title":"E of MC photons;E [GeV];Events",           "bin":50,	"xmin":0,		"xmax":80},
	"FSGenPhoton_pt":		{"name":"FSGenPhoton_pt",		"title":"p_{T} of MC photons;p_{T} [GeV];Events",   "bin":50,	"xmin":0,		"xmax":90},
	"FSGenPhoton_p":		{"name":"FSGenPhoton_p",		"title":"p of MC photons;p [GeV];Events",           "bin":50,	"xmin":0,		"xmax":90},
	"FSGenPhoton_px":		{"name":"FSGenPhoton_px",		"title":"p_{x} of MC photons;p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenPhoton_py":		{"name":"FSGenPhoton_py",		"title":"p_{y} of MC photons;p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenPhoton_pz":		{"name":"FSGenPhoton_pz",		"title":"p_{z} of MC photons;p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenPhoton_eta":		{"name":"FSGenPhoton_eta",		"title":"#eta of MC photons;#eta;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	"FSGenPhoton_theta":	{"name":"FSGenPhoton_theta",	"title":"#theta of MC photons;#theta;Events",       "bin":50,	"xmin":0,		"xmax":4},
	"FSGenPhoton_phi":		{"name":"FSGenPhoton_phi",		"title":"#phi of MC photons;#phi;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	
	# MC e-
	"n_FSGenElectron":	  	{"name":"n_FSGenElectron",		"title":"Number of MC electrons;N;Events",              "bin":50,	"xmin":0,		"xmax":10},
	"FSGenElectron_e":		{"name":"FSGenElectron_e",		"title":"E of MC electrons;E [GeV];Events",             "bin":60,	"xmin":0,		"xmax":120},
	"FSGenElectron_mass":	{"name":"FSGenElectron_mass",	"title":"m of MC electrons;m [GeV];Events",             "bin":50,	"xmin":0,		"xmax":1},
	"FSGenElectron_pt":  	{"name":"FSGenElectron_pt",		"title":"p_{T} of MC electrons;p_{T} [GeV];Events",     "bin":60,	"xmin":0,		"xmax":120},
	"FSGenElectron_p":	 	{"name":"FSGenElectron_p",		"title":"p of MC electrons;p [GeV];Events",             "bin":60,	"xmin":0,		"xmax":120},
	"FSGenElectron_px":		{"name":"FSGenElectron_px",		"title":"p_{x} of MC electrons;p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenElectron_py":		{"name":"FSGenElectron_py",		"title":"p_{y} of MC electrons;p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenElectron_pz":		{"name":"FSGenElectron_pz",		"title":"p_{z} of MC electrons;p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenElectron_eta":	{"name":"FSGenElectron_eta",	"title":"#eta of MC electrons;#eta;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"FSGenElectron_theta":	{"name":"FSGenElectron_theta",	"title":"#theta of MC electrons;#theta;Events",         "bin":50,	"xmin":0,		"xmax":4},
	"FSGenElectron_phi":	{"name":"FSGenElectron_phi",	"title":"#phi of MC electrons;#phi;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"FSGenElectron_charge":	{"name":"FSGenElectron_charge",	"title":"Charge q of MC electrons;q;Events",            "bin":3,	"xmin":-1.5,	"xmax":1.5},
	
	# MC mu
	"n_FSGenMuon":	  	{"name":"n_FSGenMuon",		"title":"Number of MC muons;N;Events",              "bin":50,	"xmin":0,		"xmax":10},
	"FSGenMuon_e":		{"name":"FSGenMuon_e",		"title":"E of MC muons;E [GeV];Events",             "bin":60,	"xmin":0,		"xmax":120},
	"FSGenMuon_mass":	{"name":"FSGenMuon_mass",	"title":"m of MC muons;m [GeV];Events",             "bin":50,	"xmin":0,		"xmax":1},
	"FSGenMuon_pt":  	{"name":"FSGenMuon_pt",		"title":"p_{T} of MC muons;p_{T} [GeV];Events",     "bin":60,	"xmin":0,		"xmax":120},
	"FSGenMuon_p":	 	{"name":"FSGenMuon_p",		"title":"p of MC muons;p [GeV];Events",             "bin":60,	"xmin":0,		"xmax":120},
	"FSGenMuon_px":		{"name":"FSGenMuon_px",		"title":"p_{x} of MC muons;p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenMuon_py":		{"name":"FSGenMuon_py",		"title":"p_{y} of MC muons;p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenMuon_pz":		{"name":"FSGenMuon_pz",		"title":"p_{z} of MC muons;p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"FSGenMuon_eta":	{"name":"FSGenMuon_eta",	"title":"#eta of MC muons;#eta;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"FSGenMuon_theta":	{"name":"FSGenMuon_theta",	"title":"#theta of MC muons;#theta;Events",         "bin":50,	"xmin":0,		"xmax":4},
	"FSGenMuon_phi":	{"name":"FSGenMuon_phi",	"title":"#phi of MC muons;#phi;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"FSGenMuon_charge":	{"name":"FSGenMuon_charge",	"title":"Charge q of MC muons;q;Events",            "bin":3,	"xmin":-1.5,	"xmax":1.5},
	
	# MC scalar
	"Gen_scalar0_m":		{"name":"Gen_scalar0_m",		"title":"m_{s} of 1^{st} MC scalar;m_{s} [GeV];Events",					"bin":140,	"xmin":0,		"xmax":70},
	"Gen_scalar0_pt":		{"name":"Gen_scalar0_pt",		"title":"p_{T} of 1^{st} MC scalar;p_{T} [GeV];Events",					"bin":60,	"xmin":0,		"xmax":120},
	"Gen_scalar1_m":		{"name":"Gen_scalar1_m",		"title":"m_{s} of 2^{nd} MC scalar;m_{s} [GeV];Events",					"bin":140,	"xmin":0,		"xmax":70},
	"Gen_scalar1_pt":		{"name":"Gen_scalar1_pt",		"title":"p_{T} of 2^{nd} MC scalar;p_{T} [GeV];Events",					"bin":60,	"xmin":0,		"xmax":120},
	"GenScalar0_vertex_x":	{"name":"GenScalar0_vertex_x",	"title":"x coordinate of 1^{st} MC scalar vertex;x [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"GenScalar0_vertex_y":	{"name":"GenScalar0_vertex_y",	"title":"y coordinate of 1^{st} MC scalar vertex;y [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"GenScalar0_vertex_z":	{"name":"GenScalar0_vertex_z",	"title":"z coordinate of 1^{st} MC scalar vertex;z [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"GenScalar1_vertex_x":	{"name":"GenScalar1_vertex_x",	"title":"x coordinate of 2^{nd} MC scalar vertex;x [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"GenScalar1_vertex_y":	{"name":"GenScalar1_vertex_y",	"title":"y coordinate of 2^{nd} MC scalar vertex;y [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"GenScalar1_vertex_z":	{"name":"GenScalar1_vertex_z",	"title":"z coordinate of 2^{nd} MC scalar vertex;z [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
    "GenScalar0_Lxyz":		{"name": "GenScalar0_Lxyz",		"title":"Displacement L_{xyz} of 1^{st} MC scalar;L_{xyz} [mm];Events",	"bin": 200, "xmin": 0,		"xmax":2000},
    "GenScalar1_Lxyz":		{"name": "GenScalar1_Lxyz",		"title":"Displacement L_{xyz} of 2^{nd} MC scalar;L_{xyz} [mm];Events",	"bin": 200, "xmin": 0,		"xmax":2000},
	
	# RECO k+
	"n_RecoKplus":	  	{"name":"n_RecoKplus",	   		"title":"Number of reco K^{#pm};N;Events",              "bin":60,	"xmin":-0.5,	"xmax":59.5}, #each bin is centered on integer
	"RecoKplus_e":	  	{"name":"RecoKplus_e",	   		"title":"E of reco K^{#pm};E [GeV];Events",             "bin":50,	"xmin":0,		"xmax":100},
	"RecoKplus_mass":	{"name":"RecoKplus_mass",		"title":"m of reco K^{#pm};m [GeV];Events",             "bin":50,	"xmin":0,		"xmax":1},
	"RecoKplus_p":	  	{"name":"RecoKplus_p",	   		"title":"p of reco K^{#pm};p [GeV];Events",             "bin":50,	"xmin":0,		"xmax":100},
	"RecoKplus_pt":	  	{"name":"RecoKplus_pt",	   		"title":"p_{T} of reco K^{#pm};p_{T} [GeV];Events",     "bin":50,	"xmin":0,		"xmax":100},
	"RecoKplus_px":	  	{"name":"RecoKplus_px",	   		"title":"p_{x} of reco K^{#pm};p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoKplus_py":	  	{"name":"RecoKplus_py",	   		"title":"p_{y} of reco K^{#pm};p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoKplus_pz":	  	{"name":"RecoKplus_pz",	   		"title":"p_{z} of reco K^{#pm};p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoKplus_charge":	{"name":"RecoKplus_charge",		"title":"Charge q of reco K^{#pm};q;Events",            "bin":3,	"xmin":-1.5,	"xmax":1.5},
	"RecoKplus_eta":	{"name":"RecoKplus_eta",		"title":"#eta of reco K^{#pm};#eta;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"RecoKplus_theta":	{"name":"RecoKplus_theta",		"title":"#theta of reco K^{#pm};#theta;Events",         "bin":50,	"xmin":0,		"xmax":4},
	"RecoKplus_phi":	{"name":"RecoKplus_phi",		"title":"#phi of reco K^{#pm};#phi;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	
	# RECO gamma
	"n_RecoPhotons":	{"name":"n_RecoPhotons",	"title":"Number of reco photons;N;Events",              "bin":100,	"xmin":0,		"xmax":100},
	"RecoPhoton_e":		{"name":"RecoPhoton_e",		"title":"E of reco photons;E [GeV];Events",             "bin":50,	"xmin":0,		"xmax":180},
	"RecoPhoton_p":		{"name":"RecoPhoton_p",		"title":"p of reco photons;p [GeV];Events",             "bin":50,	"xmin":0,		"xmax":180},
	"RecoPhoton_pt":	{"name":"RecoPhoton_pt",	"title":"p_{T} of reco photons;p_{T} [GeV];Events",     "bin":50,	"xmin":0,		"xmax":180},
	"RecoPhoton_px":	{"name":"RecoPhoton_px",	"title":"p_{x} of reco photons;p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoPhoton_py":	{"name":"RecoPhoton_py",	"title":"p_{y} of reco photons;p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoPhoton_pz":	{"name":"RecoPhoton_pz",	"title":"p_{z} of reco photons;p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	
	# RECO e-
	"n_RecoElectrons":		{"name":"n_RecoElectrons",		"title":"Number of reco electrons;N;Events",                "bin":50, 	"xmin":0,		"xmax":10},
	"RecoElectron_e":		{"name":"RecoElectron_e",		"title":"E of reco electrons;E [GeV];Events",               "bin":60, 	"xmin":0,		"xmax":120},
	"RecoElectron_mass":	{"name":"RecoElectron_mass",	"title":"m of reco electrons;m [GeV];Events",               "bin":50, 	"xmin":0,		"xmax":1},
	"RecoElectron_p":		{"name":"RecoElectron_p",		"title":"p of reco electrons;p [GeV];Events",               "bin":60, 	"xmin":0,		"xmax":120},
	"RecoElectron_pt":		{"name":"RecoElectron_pt",		"title":"p_{T} of reco electrons;p_{T} [GeV];Events",       "bin":60, 	"xmin":0,		"xmax":120},
	"RecoElectron_px":		{"name":"RecoElectron_px",		"title":"p_{x} of reco electrons;p_{x} [GeV];Events",       "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoElectron_py":		{"name":"RecoElectron_py",		"title":"p_{y} of reco electrons;p_{y} [GeV];Events",       "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoElectron_pz":		{"name":"RecoElectron_pz",		"title":"p_{z} of reco electrons;p_{z} [GeV];Events",       "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoElectron_charge":	{"name":"RecoElectron_charge",	"title":"Charge q of reco electrons;q;Events",              "bin":3, 	"xmin":-1.5,	"xmax":1.5},
	
	# RECO mu
	"n_RecoMuons":		{"name":"n_RecoMuons",		"title":"Number of reco muons;N;Events",            "bin":50,	"xmin":0,		"xmax":10},
	"RecoMuon_e":		{"name":"RecoMuon_e",		"title":"E of reco muons;E [GeV];Events",           "bin":60,	"xmin":0,		"xmax":120},
	"RecoMuon_mass":	{"name":"RecoMuon_mass",	"title":"m of reco muons;m [GeV];Events",           "bin":50,	"xmin":0,		"xmax":1},
	"RecoMuon_p":		{"name":"RecoMuon_p",		"title":"p of reco muons;p [GeV];Events",           "bin":60,	"xmin":0,		"xmax":120},
	"RecoMuon_pt":		{"name":"RecoMuon_pt",		"title":"p_{T} of reco muons;p_{T} [GeV];Events",   "bin":60,	"xmin":0,		"xmax":120},
	"RecoMuon_px":		{"name":"RecoMuon_px",		"title":"p_{x} of reco muons;p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"RecoMuon_py":		{"name":"RecoMuon_py",		"title":"p_{y} of reco muons;p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"RecoMuon_pz":		{"name":"RecoMuon_pz",		"title":"p_{z} of reco muons;p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"RecoMuon_charge":	{"name":"RecoMuon_charge",	"title":"Charge q of reco muons;q;Events",          "bin":3,	"xmin":-1.5,	"xmax":1.5},
	
	# RECO lepton
	"n_RecoLeptons":		{"name":"n_RecoLeptons",		"title":"Number of reco leptons;N;Events",          "bin":50, 	"xmin":0,		"xmax":10},
	"RecoLepton_e":			{"name":"RecoLepton_e",			"title":"E of reco leptons;E [GeV];Events",         "bin":50, 	"xmin":0,		"xmax":100},
	"RecoLepton_mass":		{"name":"RecoLepton_mass",		"title":"m of reco leptons;m [GeV];Events",         "bin":50, 	"xmin":0,		"xmax":1},
	"RecoLepton_p":			{"name":"RecoLepton_p",			"title":"p of reco leptons;p [GeV];Events",         "bin":50, 	"xmin":0,		"xmax":100},
	"RecoLepton_pt":		{"name":"RecoLepton_pt",		"title":"p_{T} of reco leptons;p_{T} [GeV];Events", "bin":50, 	"xmin":0,		"xmax":100},
	"RecoLepton_px":		{"name":"RecoLepton_px",		"title":"p_{x} of reco leptons;p_{x} [GeV];Events", "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoLepton_py":		{"name":"RecoLepton_py",		"title":"p_{y} of reco leptons;p_{y} [GeV];Events", "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoLepton_pz":		{"name":"RecoLepton_pz",		"title":"p_{z} of reco leptons;p_{z} [GeV];Events", "bin":100, 	"xmin":-120,	"xmax":120},
	"RecoLepton_charge":	{"name":"RecoLepton_charge",	"title":"Charge q of reco leptons;q;Events",        "bin":3, 	"xmin":-1.5,	"xmax":1.5},
	"RecoLepton_eta":		{"name":"RecoLepton_eta",		"title":"#eta of reco leptons;#eta;Events",         "bin":50,	"xmin":-4,		"xmax":4},
	"RecoLepton_theta":		{"name":"RecoLepton_theta",		"title":"#theta of reco leptons;#theta;Events",     "bin":50,	"xmin":0,		"xmax":4},
	"RecoLepton_phi":		{"name":"RecoLepton_phi",		"title":"#phi of reco leptons;#phi;Events",         "bin":50,	"xmin":-4,		"xmax":4},
 
	# RECO H
	"RecoHiggs_e":		{"name":"RecoHiggs_e",		"title":"E of reco Higgs boson;E [GeV];Events",             "bin":50,	"xmin":0,		"xmax":180},
	"RecoHiggs_mass":	{"name":"RecoHiggs_mass",	"title":"m_{H} of reco Higgs boson;m_{H} [GeV];Events",     "bin":60,	"xmin":100,		"xmax":130}, # (xmax-xmin)/bins = bin width
	"RecoHiggs_p":		{"name":"RecoHiggs_p",		"title":"p of reco Higgs boson;p [GeV];Events",             "bin":50,	"xmin":0,		"xmax":90},
	"RecoHiggs_pt":		{"name":"RecoHiggs_pt",		"title":"p_{T} of reco Higgs boson;p_{T} [GeV];Events",     "bin":50,	"xmin":0,		"xmax":90},
	"RecoHiggs_px":		{"name":"RecoHiggs_px",		"title":"p_{x} of reco Higgs boson;p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoHiggs_py":		{"name":"RecoHiggs_py",		"title":"p_{y} of reco Higgs boson;p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoHiggs_pz":		{"name":"RecoHiggs_pz",		"title":"p_{z} of reco Higgs boson;p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoHiggs_eta":	{"name":"RecoHiggs_eta",	"title":"#eta of reco Higgs boson;#eta;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"RecoHiggs_theta":	{"name":"RecoHiggs_theta",	"title":"#theta of reco Higgs boson;#theta;Events",         "bin":50,	"xmin":0,		"xmax":4},
	"RecoHiggs_phi":	{"name":"RecoHiggs_phi",	"title":"#phi of reco Higgs boson;#phi;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	
	# RECO IND k+
	"Kplus_0_m":	{"name":"Kplus_0_m",	"title":"m of 1^{st} reco K^{#pm};m [GeV];Events",              "bin":50,	"xmin":0,		"xmax":1},
	"Kplus_0_e":	{"name":"Kplus_0_e",	"title":"E of 1^{st} reco K^{#pm};E [GeV];Events",              "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_0_p": 	{"name":"Kplus_0_p",	"title":"p of 1^{st} reco K^{#pm};p [GeV];Events",              "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_0_pt":	{"name":"Kplus_0_pt",	"title":"p_{T} of 1^{st} reco K^{#pm};p_{T} [GeV];Events",      "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_0_px":	{"name":"Kplus_0_px",	"title":"p_{x} of 1^{st} reco K^{#pm};p_{x} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_0_py":	{"name":"Kplus_0_py",	"title":"p_{y} of 1^{st} reco K^{#pm};p_{y} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_0_pz":	{"name":"Kplus_0_pz",	"title":"p_{z} of 1^{st} reco K^{#pm};p_{z} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_0_eta":	{"name":"Kplus_0_eta",	"title":"#eta of 1^{st} reco K^{#pm};#eta;Events",              "bin":50,	"xmin":-4,		"xmax":4},
	"Kplus_0_phi":	{"name":"Kplus_0_phi",	"title":"#phi of 1^{st} reco K^{#pm};#phi;Events",              "bin":50,	"xmin":-4,		"xmax":4},
	
	"Kplus_1_m":	{"name":"Kplus_1_m",	"title":"m of 2^{nd} reco K^{#pm};m [GeV];Events",              "bin":50,	"xmin":0,		"xmax":1},
	"Kplus_1_e":	{"name":"Kplus_1_e",	"title":"E of 2^{nd} reco K^{#pm};E [GeV];Events",              "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_1_p": 	{"name":"Kplus_1_p",	"title":"p of 2^{nd} reco K^{#pm};p [GeV];Events",              "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_1_pt":	{"name":"Kplus_1_pt",	"title":"p_{T} of 2^{nd} reco K^{#pm};p_{T} [GeV];Events",      "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_1_px":	{"name":"Kplus_1_px",	"title":"p_{x} of 2^{nd} reco K^{#pm};p_{x} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_1_py":	{"name":"Kplus_1_py",	"title":"p_{y} of 2^{nd} reco K^{#pm};p_{y} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_1_pz":	{"name":"Kplus_1_pz",	"title":"p_{z} of 2^{nd} reco K^{#pm};p_{z} [GeV];Events",      "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_1_eta":	{"name":"Kplus_1_eta",	"title":"#eta of 2^{nd} reco K^{#pm};#eta;Events",              "bin":50,	"xmin":-4,		"xmax":4},
	"Kplus_1_phi":	{"name":"Kplus_1_phi",	"title":"#phi of 2^{nd} reco K^{#pm};#phi;Events",              "bin":50,	"xmin":-4,		"xmax":4},
	
	"Kplus_2_m":	{"name":"Kplus_2_m",	"title":"m of the third reco K^{#pm};m [GeV];Events",           "bin":50,	"xmin":0,		"xmax":1},
	"Kplus_2_e":	{"name":"Kplus_2_e",	"title":"E of the third reco K^{#pm};E [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_2_p": 	{"name":"Kplus_2_p",	"title":"p of the third reco K^{#pm};p [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_2_pt":	{"name":"Kplus_2_pt",	"title":"p_{T} of the third reco K^{#pm};p_{T} [GeV];Events",   "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_2_px":	{"name":"Kplus_2_px",	"title":"p_{x} of the third reco K^{#pm};p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_2_py":	{"name":"Kplus_2_py",	"title":"p_{y} of the third reco K^{#pm};p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_2_pz":	{"name":"Kplus_2_pz",	"title":"p_{z} of the third reco K^{#pm};p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_2_eta":	{"name":"Kplus_2_eta",	"title":"#eta of the third reco K^{#pm};#eta;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	"Kplus_2_phi":	{"name":"Kplus_2_phi",	"title":"#phi of the third reco K^{#pm};#phi;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	
	"Kplus_3_m":	{"name":"Kplus_3_m",	"title":"m of the fourth reco K^{#pm};m [GeV];Events",           "bin":50,	"xmin":0,		"xmax":1},
	"Kplus_3_e":	{"name":"Kplus_3_e",	"title":"E of the fourth reco K^{#pm};E [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_3_p": 	{"name":"Kplus_3_p",	"title":"p of the fourth reco K^{#pm};p [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_3_pt":	{"name":"Kplus_3_pt",	"title":"p_{T} of the fourth reco K^{#pm};p_{T} [GeV];Events",   "bin":50,	"xmin":0,		"xmax":100},
	"Kplus_3_px":	{"name":"Kplus_3_px",	"title":"p_{x} of the fourth reco K^{#pm};p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_3_py":	{"name":"Kplus_3_py",	"title":"p_{y} of the fourth reco K^{#pm};p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_3_pz":	{"name":"Kplus_3_pz",	"title":"p_{z} of the fourth reco K^{#pm};p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Kplus_3_eta":	{"name":"Kplus_3_eta",	"title":"#eta of the fourth reco K^{#pm};#eta;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	"Kplus_3_phi":	{"name":"Kplus_3_phi",	"title":"#phi of the fourth reco K^{#pm};#phi;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	
	# RECO Z
	"RecoZ_e":		{"name":"RecoZ_e",		"title":"E of reco Z boson;E [GeV];Events",             "bin":120,	"xmin":0,		"xmax":240},
	"RecoZ_mass":	{"name":"RecoZ_mass",	"title":"m_{Z} of reco Z boson;m_{Z} [GeV];Events",     "bin":120,	"xmin":0,		"xmax":240},
	"RecoZ_p":		{"name":"RecoZ_p",		"title":"p of reco Z boson;p [GeV];Events",             "bin":50,	"xmin":0,		"xmax":100},
	"RecoZ_pt":		{"name":"RecoZ_pt",		"title":"p_{T} of reco Z boson;p_{T} [GeV];Events",     "bin":50,	"xmin":0,		"xmax":90},
	"RecoZ_px":		{"name":"RecoZ_px",		"title":"p_{x} of reco Z boson;p_{x} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoZ_py":		{"name":"RecoZ_py",		"title":"p_{y} of reco Z boson;p_{y} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoZ_pz":		{"name":"RecoZ_pz",		"title":"p_{z} of reco Z boson;p_{z} [GeV];Events",     "bin":100,	"xmin":-120,	"xmax":120},
	"RecoZ_eta":	{"name":"RecoZ_eta",	"title":"#eta of reco Z boson;#eta;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"RecoZ_phi":	{"name":"RecoZ_phi",	"title":"#phi of reco Z boson;#phi;Events",             "bin":50,	"xmin":-4,		"xmax":4},
	"RecoZ_theta":	{"name":"RecoZ_theta",	"title":"#theta of reco Z boson;#theta;Events",         "bin":50,	"xmin":0,		"xmax":4},
	
	# RECO IND lepton
	"Lepton_0_m":	{"name":"Lepton_0_m",	"title":"m of 1^{st} reco lepton;m [GeV];Events",           "bin":50,	"xmin":0,		"xmax":1},
	"Lepton_0_e":	{"name":"Lepton_0_e",	"title":"E of 1^{st} reco lepton;E [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Lepton_0_p": 	{"name":"Lepton_0_p",	"title":"p of 1^{st} reco lepton;p [GeV];Events",           "bin":50,	"xmin":0,		"xmax":90},
	"Lepton_0_pt":	{"name":"Lepton_0_pt",	"title":"p_{T} of 1^{st} reco lepton;p_{T} [GeV];Events",   "bin":50,	"xmin":0,		"xmax":90},
	"Lepton_0_px":	{"name":"Lepton_0_px",	"title":"p_{x} of 1^{st} reco lepton;p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_0_py":	{"name":"Lepton_0_py",	"title":"p_{y} of 1^{st} reco lepton;p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_0_pz":	{"name":"Lepton_0_pz",	"title":"p_{z} of 1^{st} reco lepton;p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_0_eta":	{"name":"Lepton_0_eta",	"title":"#eta of 1^{st} reco lepton;#eta;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	"Lepton_0_phi":	{"name":"Lepton_0_phi",	"title":"#phi of 1^{st} reco lepton;#phi;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	
	"Lepton_1_m":	{"name":"Lepton_1_m",	"title":"m of 2^{nd} reco lepton;m [GeV];Events",           "bin":50,	"xmin":0,		"xmax":1},
	"Lepton_1_e":	{"name":"Lepton_1_e",	"title":"E of 2^{nd} reco lepton;E [GeV];Events",           "bin":50,	"xmin":0,		"xmax":100},
	"Lepton_1_p": 	{"name":"Lepton_1_p",	"title":"p of 2^{nd} reco lepton;p [GeV];Events",           "bin":50,	"xmin":0,		"xmax":90},
	"Lepton_1_pt":	{"name":"Lepton_1_pt",	"title":"p_{T} of 2^{nd} reco lepton;p_{T} [GeV];Events",   "bin":50,	"xmin":0,		"xmax":90},
	"Lepton_1_px":	{"name":"Lepton_1_px",	"title":"p_{x} of 2^{nd} reco lepton;p_{x} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_1_py":	{"name":"Lepton_1_py",	"title":"p_{y} of 2^{nd} reco lepton;p_{y} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_1_pz":	{"name":"Lepton_1_pz",	"title":"p_{z} of 2^{nd} reco lepton;p_{z} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"Lepton_1_eta":	{"name":"Lepton_1_eta",	"title":"#eta of 2^{nd} reco lepton;#eta;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	"Lepton_1_phi":	{"name":"Lepton_1_phi",	"title":"#phi of 2^{nd} reco lepton;#phi;Events",           "bin":50,	"xmin":-4,		"xmax":4},
	
	"scalar_0_m":		{"name":"scalar_0_m",		"title":"m_{s} of 1^{st} reco scalar;m_{s} [GeV];Events",  "bin":50,	"xmin":0,		"xmax":100},
	"scalar_0_e":		{"name":"scalar_0_e",		"title":"E of 1^{st} reco scalar;E [GeV];Events",          "bin":75,	"xmin":0,		"xmax":150},
	"scalar_0_p":		{"name":"scalar_0_p",		"title":"p of 1^{st} reco scalar;p [GeV];Events",          "bin":75,	"xmin":0,		"xmax":150},
	"scalar_0_pt":		{"name":"scalar_0_pt",		"title":"p_{T} of 1^{st} reco scalar;p_{T} [GeV];Events",  "bin":75,	"xmin":0,		"xmax":150},
	"scalar_0_px":		{"name":"scalar_0_px",		"title":"p_{x} of 1^{st} reco scalar;p_{x} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_0_py":		{"name":"scalar_0_py",		"title":"p_{y} of 1^{st} reco scalar;p_{y} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_0_pz":		{"name":"scalar_0_pz",		"title":"p_{z} of 1^{st} reco scalar;p_{z} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_0_eta":		{"name":"scalar_0_eta",		"title":"#eta of 1^{st} reco scalar;#eta;Events",          "bin":50,	"xmin":-4,		"xmax":4},
	"scalar_0_phi":		{"name":"scalar_0_phi",		"title":"#phi of 1^{st} reco scalar;#phi;Events",          "bin":50,	"xmin":-4,		"xmax":4},
	"scalar_0_theta":	{"name":"scalar_0_theta",	"title":"#theta of 1^{st} reco scalar;#theta;Events",      "bin":50,	"xmin":0,		"xmax":4},
	
	"scalar_1_m":		{"name":"scalar_1_m",		"title":"m_{s} of 2^{nd} reco scalar;m_{s} [GeV];Events",  "bin":50,	"xmin":0,		"xmax":100},
	"scalar_1_e":		{"name":"scalar_1_e",		"title":"E of 2^{nd} reco scalar;E [GeV];Events",          "bin":75,	"xmin":0,		"xmax":150},
	"scalar_1_p":		{"name":"scalar_1_p",		"title":"p of 2^{nd} reco scalar;p [GeV];Events",          "bin":75,	"xmin":0,		"xmax":150},
	"scalar_1_pt":		{"name":"scalar_1_pt",		"title":"p_{T} of 2^{nd} reco scalar;p_{T} [GeV];Events",  "bin":75,	"xmin":0,		"xmax":150},
	"scalar_1_px":		{"name":"scalar_1_px",		"title":"p_{x} of 2^{nd} reco scalar;p_{x} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_1_py":		{"name":"scalar_1_py",		"title":"p_{y} of 2^{nd} reco scalar;p_{y} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_1_pz":		{"name":"scalar_1_pz",		"title":"p_{z} of 2^{nd} reco scalar;p_{z} [GeV];Events",  "bin":100,	"xmin":-120,	"xmax":120},
	"scalar_1_eta":		{"name":"scalar_1_eta",		"title":"#eta of 2^{nd} reco scalar;#eta;Events",          "bin":50,	"xmin":-4,		"xmax":4},
	"scalar_1_phi":		{"name":"scalar_1_phi",		"title":"#phi of second reco scalar;#phi;Events",          "bin":50,	"xmin":-4,		"xmax":4},
					
	"dm_12":			{"name":"dm_12",			"title":"#Delta|m| of kaon pair 12;#Delta m [GeV];Events",  "bin":50,	"xmin":0,	"xmax":20},
	"dm_13":			{"name":"dm_13",			"title":"#Delta|m| of kaon pair 13;#Delta m [GeV];Events",  "bin":50,	"xmin":0,	"xmax":20},
	"dm_14":			{"name":"dm_14",			"title":"#Delta|m| of kaon pair 14;#Delta m [GeV];Events",  "bin":50,	"xmin":0,	"xmax":20},
	"mass_diff_min":	{"name":"mass_diff_min",	"title":"Minimum #Delta m_{s};#Delta m_{s} [GeV];Events",   "bin":50,	"xmin":0,	"xmax":2},
	
	"RecoEmiss_e":		{"name":"RecoEmiss_e",		"title":"E_{miss};E_{miss} [GeV];Events",           "bin":120,	"xmin":0,	"xmax":240},
	"RecoEmiss_mass":	{"name":"RecoEmiss_mass",	"title":"m_{miss};m_{miss} [GeV];Events",           "bin":120,	"xmin":0,	"xmax":240},
	"RecoEmiss_p":		{"name":"RecoEmiss_p",		"title":"p_{miss};p_{miss} [GeV];Events",           "bin":60,	"xmin":0,	"xmax":120},
	"RecoEmiss_pt":		{"name":"RecoEmiss_pt",		"title":"p_{T}^{miss};p_{T}^{miss} [GeV];Events",   "bin":60,	"xmin":0,	"xmax":120},
	"RecoEmiss_px":		{"name":"RecoEmiss_px",		"title":"p_{x}^{miss};p_{x}^{miss} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"RecoEmiss_py":		{"name":"RecoEmiss_py",		"title":"p_{y}^{miss};p_{y}^{miss} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	"RecoEmiss_pz":		{"name":"RecoEmiss_pz",		"title":"p_{z}^{miss};p_{z}^{miss} [GeV];Events",   "bin":100,	"xmin":-120,	"xmax":120},
	
	"RecoLeptonIP_px":	{"name":"RecoLeptonIP_px",	"title":"x coordinate of reco dilepton vertex;x [mm];Events",   "bin":100,	"xmin":-1,	"xmax":1},
	"RecoLeptonIP_py":	{"name":"RecoLeptonIP_py",	"title":"y coordinate of reco dilepton vertex;y [mm];Events",   "bin":100,	"xmin":-1,	"xmax":1},
	"RecoLeptonIP_pz":	{"name":"RecoLeptonIP_pz",	"title":"z coordinate of reco dilepton vertex;z [mm];Events",   "bin":100,	"xmin":-1,	"xmax":1},
 
	"RecoKplusIP_px":	    {"name":"RecoKplusIP_px",	        "title":"x coordinate of reco K^{#pm} vertex;x [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoKplusIP_py":	    {"name":"RecoKplusIP_py",	        "title":"y coordinate of reco K^{#pm} vertex;y [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoKplusIP_pz":       {"name":"RecoKplusIP_pz",           "title":"z coordinate of reco K^{#pm} vertex;z [mm];Events",		"bin":100,	"xmin":-2000,	"xmax":2000},
    "RecoKplusTrack_absD0": {"name": "RecoKplusTrack_absD0",    "title":"|d_{0}| of reco K^{#pm};log_{10}(|d_{0}| / mm);Events",	"bin":120,	"xmin":-4,		"xmax":4},
    "RecoKplusTrack_absZ0": {"name": "RecoKplusTrack_absZ0",    "title":"|z_{0}| of reco K^{#pm};log_{10}(|z_{0}| / mm);Events",	"bin":120,	"xmin":-4,		"xmax":4},
 
	"RecoScalar0Vertex_x":	{"name":"RecoScalar0Vertex_x",	"title":"x coordinate of 1^{st} reco scalar vertex;x [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoScalar0Vertex_y":	{"name":"RecoScalar0Vertex_y",	"title":"y coordinate of 1^{st} reco scalar vertex;y [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoScalar0Vertex_z":	{"name":"RecoScalar0Vertex_z",	"title":"z coordinate of 1^{st} reco scalar vertex;z [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoScalar1Vertex_x":	{"name":"RecoScalar1Vertex_x",	"title":"x coordinate of 2^{nd} reco scalar vertex;x [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoScalar1Vertex_y":	{"name":"RecoScalar1Vertex_y",	"title":"y coordinate of 2^{nd} reco scalar vertex;y [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	"RecoScalar1Vertex_z":	{"name":"RecoScalar1Vertex_z",	"title":"z coordinate of 2^{nd} reco scalar vertex;z [mm];Events", "bin":100,	"xmin":-2000,	"xmax":2000},
	
	"RecoIP_Lxyz":		{"name":"RecoIP_Lxyz",		"title":"L_{xyz} between reco K^{#pm} vertex and dilepton vertex;L_{xyz} [mm];Events",	"bin":200,	"xmin":0,	"xmax":2000},
	"RecoScalar0_Lxyz":	{"name":"RecoScalar0_Lxyz",	"title":"L_{xyz} of 1^{st} reco scalar;log_{10}(L_{xyz} / mm);Events",					"bin":120,	"xmin":-2,	"xmax":4},
	"RecoScalar1_Lxyz":	{"name":"RecoScalar1_Lxyz",	"title":"L_{xyz} of 2^{nd} reco scalar;log_{10}(L_{xyz} / mm);Events",					"bin":120,	"xmin":-2,	"xmax":4},
}