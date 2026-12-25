import ROOT
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python"))
from signal_process_name import signal_names

# Mandatory: list of processes
processList = {name: {} for name in signal_names()}

# Input directory
# Comment out when running over centrally produced events
# Mandatory when running over privately produced events
inputDir = "/ceph/salshamaily/hss4K_FCCee/delphes"

missing = [n for n in processList if not os.path.isfile(f"{inputDir}/{n}/events.root")]
if missing:
	raise FileNotFoundError(f"{len(missing)} samples missing, e.g. {missing[:5]}")

# Production tag. This points to the yaml files for getting sample statistics
# Mandatory when running over EDM4Hep centrally produced events
# Comment out when running over privately produced events
# prodTag = "FCCee/Delphes/IDEA"

# Output directory, default is local dir
outputDir = "/ceph/salshamaily/hss4K_FCCee/all_samples/"

# Additional/custom C++ functions
includePaths = ["functions.h"]

# Optional
nCPUS      = 8
# runBatch = True
batchQueue = "workday"
compGroup  = "group_u_FCC.local_gen"

# Mandatory: RDFanalysis class where the user defines the operations on the TTree
class RDFanalysis():

	# Mandatory: analysers function, must return the last dataframe
	def analysers(df):
		df2 = (df
			.Alias("Particle0",				"_Particle_parents.index")
			.Alias("Particle1",				"_Particle_daughters.index")
			.Alias("MCRecoAssociations0",	"_RecoMCLink_from.index")
			.Alias("MCRecoAssociations1",	"_RecoMCLink_to.index")
			.Alias("Photon0",				"Photon_objIdx.index")
			.Alias("Electron0",				"Electron_objIdx.index")
			.Alias("Muon0",					"Muon_objIdx.index")

			### PARTICLES ###
			.Define("FSGenParticles",					"FCCAnalyses::MCParticle::sel_genStatus(1)(Particle)")
			.Define("FSGenParticles_charge",			"FCCAnalyses::MCParticle::get_charge(FSGenParticles)")
			.Define("FSGenChargedParticles",			"FSGenParticles[abs(FSGenParticles_charge)==1]")
			.Define("FSGenChargedParticles_PID",		"FCCAnalyses::MCParticle::get_pdg(FSGenChargedParticles)")
			.Define("FSGenNonLepParticles",				"FSGenChargedParticles[abs(FSGenChargedParticles_PID)!=11 && abs(FSGenChargedParticles_PID)!=13]")
			.Define("FSGenNonLepParticles_PID",			"FCCAnalyses::MCParticle::get_pdg(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_mass",		"FCCAnalyses::MCParticle::get_mass(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_e",			"FCCAnalyses::MCParticle::get_e(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_px",			"FCCAnalyses::MCParticle::get_px(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_py",			"FCCAnalyses::MCParticle::get_py(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_pz",			"FCCAnalyses::MCParticle::get_pz(FSGenNonLepParticles)")
			.Define("FSGenNonLepParticles_tlv",			"FCCAnalyses::ZHfunctions::build_p4(FSGenNonLepParticles_px, FSGenNonLepParticles_py, FSGenNonLepParticles_pz, FSGenNonLepParticles_e)")
			.Define("FSGenNonLepParticles_tlv_mass",	"FCCAnalyses::ZHfunctions::get_mass_tlv(FSGenNonLepParticles_tlv)")

			### PHOTONS ###
			.Define("GenPhoton_PID",		"FCCAnalyses::MCParticle::sel_pdgID(22, false)(Particle)")
			.Define("FSGenPhoton",			"FCCAnalyses::MCParticle::sel_genStatus(1)(GenPhoton_PID)")
			.Define("n_FSGenPhoton",		"FCCAnalyses::MCParticle::get_n(FSGenPhoton)")
			.Define("FSGenPhoton_e",		"FCCAnalyses::MCParticle::get_e(FSGenPhoton)")
			.Define("FSGenPhoton_p",		"FCCAnalyses::MCParticle::get_p(FSGenPhoton)")
			.Define("FSGenPhoton_pt",		"FCCAnalyses::MCParticle::get_pt(FSGenPhoton)")
			.Define("FSGenPhoton_px",		"FCCAnalyses::MCParticle::get_px(FSGenPhoton)")
			.Define("FSGenPhoton_py",		"FCCAnalyses::MCParticle::get_py(FSGenPhoton)")
			.Define("FSGenPhoton_pz",		"FCCAnalyses::MCParticle::get_pz(FSGenPhoton)")
			.Define("FSGenPhoton_eta",		"FCCAnalyses::MCParticle::get_eta(FSGenPhoton)")
			.Define("FSGenPhoton_theta",	"FCCAnalyses::MCParticle::get_theta(FSGenPhoton)")
			.Define("FSGenPhoton_phi",		"FCCAnalyses::MCParticle::get_phi(FSGenPhoton)")
			.Define("FSGenPhoton_charge",	"FCCAnalyses::MCParticle::get_charge(FSGenPhoton)")
			
   			.Define("RecoPhotons",			"auto v = ReconstructedParticle::get(Photon0, ReconstructedParticles); return ROOT::VecOps::Take(v, ROOT::VecOps::Argsort(-ReconstructedParticle::get_pt(v)));")
			.Define("n_RecoPhotons",		"ReconstructedParticle::get_n(RecoPhotons)")
			.Define("RecoPhoton_e",			"ReconstructedParticle::get_e(RecoPhotons)")
			.Define("RecoPhoton_p",			"ReconstructedParticle::get_p(RecoPhotons)")
			.Define("RecoPhoton_pt",		"ReconstructedParticle::get_pt(RecoPhotons)")
			.Define("RecoPhoton_px",		"ReconstructedParticle::get_px(RecoPhotons)")
			.Define("RecoPhoton_py",		"ReconstructedParticle::get_py(RecoPhotons)")
			.Define("RecoPhoton_pz",		"ReconstructedParticle::get_pz(RecoPhotons)")
			.Define("RecoPhoton_eta",		"ReconstructedParticle::get_eta(RecoPhotons)")
			.Define("RecoPhoton_theta",		"ReconstructedParticle::get_theta(RecoPhotons)")
			.Define("RecoPhoton_phi",		"ReconstructedParticle::get_phi(RecoPhotons)")
			.Define("RecoPhoton_charge",	"ReconstructedParticle::get_charge(RecoPhotons)")

			### ELECTRONS ###
			.Define("GenElectron_PID",				"FCCAnalyses::MCParticle::sel_pdgID(11, true)(Particle)")
			.Define("FSGenElectron",				"FCCAnalyses::MCParticle::sel_genStatus(1)(GenElectron_PID)")
			.Define("n_FSGenElectron",				"FCCAnalyses::MCParticle::get_n(FSGenElectron)")
			.Define("FSGenElectron_e",				"FCCAnalyses::MCParticle::get_e(FSGenElectron)")
			.Define("FSGenElectron_mass",			"FCCAnalyses::MCParticle::get_mass(FSGenElectron)")
			.Define("FSGenElectron_p",				"FCCAnalyses::MCParticle::get_p(FSGenElectron)")
			.Define("FSGenElectron_pt",				"FCCAnalyses::MCParticle::get_pt(FSGenElectron)")
			.Define("FSGenElectron_px",				"FCCAnalyses::MCParticle::get_px(FSGenElectron)")
			.Define("FSGenElectron_py",				"FCCAnalyses::MCParticle::get_py(FSGenElectron)")
			.Define("FSGenElectron_pz",				"FCCAnalyses::MCParticle::get_pz(FSGenElectron)")
			.Define("FSGenElectron_eta",			"FCCAnalyses::MCParticle::get_eta(FSGenElectron)")
			.Define("FSGenElectron_theta",			"FCCAnalyses::MCParticle::get_theta(FSGenElectron)")
			.Define("FSGenElectron_phi",			"FCCAnalyses::MCParticle::get_phi(FSGenElectron)")
			.Define("FSGenElectron_charge",			"FCCAnalyses::MCParticle::get_charge(FSGenElectron)")
			.Define("FSGenElectron_vertex_x",		"FCCAnalyses::MCParticle::get_vertex_x(FSGenElectron)")
			.Define("FSGenElectron_vertex_y",		"FCCAnalyses::MCParticle::get_vertex_y(FSGenElectron)")
			.Define("FSGenElectron_vertex_z",		"FCCAnalyses::MCParticle::get_vertex_z(FSGenElectron)")
			
   			.Define("RecoElectrons",				"auto v = ReconstructedParticle::get(Electron0, ReconstructedParticles); return ROOT::VecOps::Take(v, ROOT::VecOps::Argsort(-ReconstructedParticle::get_pt(v)));")
			.Define("n_RecoElectrons",				"ReconstructedParticle::get_n(RecoElectrons)")
			.Define("RecoElectron_mass",			"ReconstructedParticle::get_mass(RecoElectrons)")
			.Define("RecoElectron_charge",			"ReconstructedParticle::get_charge(RecoElectrons)")
			.Define("RecoElectron_e",				"ReconstructedParticle::get_e(RecoElectrons)")
			.Define("RecoElectron_p",				"ReconstructedParticle::get_p(RecoElectrons)")
			.Define("RecoElectron_pt",				"ReconstructedParticle::get_pt(RecoElectrons)")
			.Define("RecoElectron_px",				"ReconstructedParticle::get_px(RecoElectrons)")
			.Define("RecoElectron_py",				"ReconstructedParticle::get_py(RecoElectrons)")
			.Define("RecoElectron_pz",				"ReconstructedParticle::get_pz(RecoElectrons)")
			.Define("RecoElectron_eta",				"ReconstructedParticle::get_eta(RecoElectrons)")
			.Define("RecoElectron_theta",			"ReconstructedParticle::get_theta(RecoElectrons)")
			.Define("RecoElectron_phi",				"ReconstructedParticle::get_phi(RecoElectrons)")
			.Define("RecoElectronTrack_absD0",		"return abs(ReconstructedParticle2Track::getRP2TRK_D0(RecoElectrons,_EFlowTrack_trackStates))")
			.Define("RecoElectronTrack_absZ0",		"return abs(ReconstructedParticle2Track::getRP2TRK_Z0(RecoElectrons,_EFlowTrack_trackStates))")
			.Define("RecoElectronTrack_absD0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_D0_sig(RecoElectrons,_EFlowTrack_trackStates))")
			.Define("RecoElectronTrack_absZ0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_Z0_sig(RecoElectrons,_EFlowTrack_trackStates))")
			.Define("RecoElectronTrack_D0cov",		"ReconstructedParticle2Track::getRP2TRK_D0_cov(RecoElectrons,_EFlowTrack_trackStates)")
			.Define("RecoElectronTrack_Z0cov",		"ReconstructedParticle2Track::getRP2TRK_Z0_cov(RecoElectrons,_EFlowTrack_trackStates)")

			### MUONS ###
			.Define("GenMuon_PID",				"FCCAnalyses::MCParticle::sel_pdgID(13, true)(Particle)")
			.Define("FSGenMuon",				"FCCAnalyses::MCParticle::sel_genStatus(1)(GenMuon_PID)")
			.Define("n_FSGenMuon",				"FCCAnalyses::MCParticle::get_n(FSGenMuon)")
			.Define("FSGenMuon_e",				"FCCAnalyses::MCParticle::get_e(FSGenMuon)")
			.Define("FSGenMuon_mass",			"FCCAnalyses::MCParticle::get_mass(FSGenMuon)")
			.Define("FSGenMuon_p",				"FCCAnalyses::MCParticle::get_p(FSGenMuon)")
			.Define("FSGenMuon_pt",				"FCCAnalyses::MCParticle::get_pt(FSGenMuon)")
			.Define("FSGenMuon_px",				"FCCAnalyses::MCParticle::get_px(FSGenMuon)")
			.Define("FSGenMuon_py",				"FCCAnalyses::MCParticle::get_py(FSGenMuon)")
			.Define("FSGenMuon_pz",				"FCCAnalyses::MCParticle::get_pz(FSGenMuon)")
			.Define("FSGenMuon_eta",			"FCCAnalyses::MCParticle::get_eta(FSGenMuon)")
			.Define("FSGenMuon_theta",			"FCCAnalyses::MCParticle::get_theta(FSGenMuon)")
			.Define("FSGenMuon_phi",			"FCCAnalyses::MCParticle::get_phi(FSGenMuon)")
			.Define("FSGenMuon_charge",			"FCCAnalyses::MCParticle::get_charge(FSGenMuon)")
			.Define("FSGenMuon_vertex_x",		"FCCAnalyses::MCParticle::get_vertex_x(FSGenMuon)")
			.Define("FSGenMuon_vertex_y",		"FCCAnalyses::MCParticle::get_vertex_y(FSGenMuon)")
			.Define("FSGenMuon_vertex_z",		"FCCAnalyses::MCParticle::get_vertex_z(FSGenMuon)")
			
   			.Define("RecoMuons",				"auto v = ReconstructedParticle::get(Muon0, ReconstructedParticles); return ROOT::VecOps::Take(v, ROOT::VecOps::Argsort(-ReconstructedParticle::get_pt(v)));")
			.Define("n_RecoMuons",				"ReconstructedParticle::get_n(RecoMuons)")
			.Define("RecoMuon_mass",			"ReconstructedParticle::get_mass(RecoMuons)")
			.Define("RecoMuon_charge",			"ReconstructedParticle::get_charge(RecoMuons)")
			.Define("RecoMuon_e",				"ReconstructedParticle::get_e(RecoMuons)")
			.Define("RecoMuon_p",				"ReconstructedParticle::get_p(RecoMuons)")
			.Define("RecoMuon_pt",				"ReconstructedParticle::get_pt(RecoMuons)")
			.Define("RecoMuon_px",				"ReconstructedParticle::get_px(RecoMuons)")
			.Define("RecoMuon_py",				"ReconstructedParticle::get_py(RecoMuons)")
			.Define("RecoMuon_pz",				"ReconstructedParticle::get_pz(RecoMuons)")
			.Define("RecoMuon_eta",				"ReconstructedParticle::get_eta(RecoMuons)")
			.Define("RecoMuon_theta",			"ReconstructedParticle::get_theta(RecoMuons)")
			.Define("RecoMuon_phi",				"ReconstructedParticle::get_phi(RecoMuons)")
			.Define("RecoMuonTrack_absD0",		"return abs(ReconstructedParticle2Track::getRP2TRK_D0(RecoMuons,_EFlowTrack_trackStates))")
			.Define("RecoMuonTrack_absZ0",		"return abs(ReconstructedParticle2Track::getRP2TRK_Z0(RecoMuons,_EFlowTrack_trackStates))")
			.Define("RecoMuonTrack_absD0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_D0_sig(RecoMuons,_EFlowTrack_trackStates))")
			.Define("RecoMuonTrack_absZ0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_Z0_sig(RecoMuons,_EFlowTrack_trackStates))")
			.Define("RecoMuonTrack_D0cov",		"ReconstructedParticle2Track::getRP2TRK_D0_cov(RecoMuons,_EFlowTrack_trackStates)")
			.Define("RecoMuonTrack_Z0cov",		"ReconstructedParticle2Track::getRP2TRK_Z0_cov(RecoMuons,_EFlowTrack_trackStates)")

			### LEPTONS ###
			.Define("RecoLeptons",				"auto v = ReconstructedParticle::merge(RecoElectrons, RecoMuons); return ROOT::VecOps::Take(v, ROOT::VecOps::Argsort(-ReconstructedParticle::get_pt(v)));")
			.Define("n_RecoLeptons",			"ReconstructedParticle::get_n(RecoLeptons)")
			.Define("RecoLepton_mass",			"ReconstructedParticle::get_mass(RecoLeptons)")
			.Define("RecoLepton_charge",		"ReconstructedParticle::get_charge(RecoLeptons)")
			.Define("RecoLepton_e",				"ReconstructedParticle::get_e(RecoLeptons)")
			.Define("RecoLepton_p",				"ReconstructedParticle::get_p(RecoLeptons)")
			.Define("RecoLepton_pt",			"ReconstructedParticle::get_pt(RecoLeptons)")
			.Define("RecoLepton_px",			"ReconstructedParticle::get_px(RecoLeptons)")
			.Define("RecoLepton_py",			"ReconstructedParticle::get_py(RecoLeptons)")
			.Define("RecoLepton_pz",			"ReconstructedParticle::get_pz(RecoLeptons)")
			.Define("RecoLepton_eta",			"ReconstructedParticle::get_eta(RecoLeptons)")
			.Define("RecoLepton_theta",			"ReconstructedParticle::get_theta(RecoLeptons)")
			.Define("RecoLepton_phi",			"ReconstructedParticle::get_phi(RecoLeptons)")
			.Define("RecoLeptonTrack",			"ReconstructedParticle2Track::getRP2TRK(RecoLeptons, _EFlowTrack_trackStates)")
			.Define("RecoLeptonTrack_absD0",	"return abs(ReconstructedParticle2Track::getRP2TRK_D0(RecoLeptons,_EFlowTrack_trackStates))")
			.Define("RecoLeptonTrack_absZ0",	"return abs(ReconstructedParticle2Track::getRP2TRK_Z0(RecoLeptons,_EFlowTrack_trackStates))")
			.Define("RecoLeptonTrack_absD0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_D0_sig(RecoLeptons,_EFlowTrack_trackStates))")
			.Define("RecoLeptonTrack_absZ0sig",	"return abs(ReconstructedParticle2Track::getRP2TRK_Z0_sig(RecoLeptons,_EFlowTrack_trackStates))")
			.Define("RecoLeptonTrack_D0cov",	"ReconstructedParticle2Track::getRP2TRK_D0_cov(RecoLeptons,_EFlowTrack_trackStates)")
			.Define("RecoLeptonTrack_Z0cov",	"ReconstructedParticle2Track::getRP2TRK_Z0_cov(RecoLeptons,_EFlowTrack_trackStates)")

			### GEN KAONS ###
			# charged kaons from the two scalars only (found as the Higgs daughters)
			.Define("GenKplus",				"FCCAnalyses::MCParticle::sel_genStatus(1)(FCCAnalyses::MCParticle::sel_pdgID(321, true)(Particle))")
			.Define("n_GenKplus",			"FCCAnalyses::MCParticle::get_n(GenKplus)")
			.Define("GenKplus_e",			"FCCAnalyses::MCParticle::get_e(GenKplus)")
			.Define("GenKplus_mass",		"FCCAnalyses::MCParticle::get_mass(GenKplus)")
			.Define("GenKplus_pt",			"FCCAnalyses::MCParticle::get_pt(GenKplus)")
			.Define("GenKplus_p",			"FCCAnalyses::MCParticle::get_p(GenKplus)")
			.Define("GenKplus_px",			"FCCAnalyses::MCParticle::get_px(GenKplus)")
			.Define("GenKplus_py",			"FCCAnalyses::MCParticle::get_py(GenKplus)")
			.Define("GenKplus_pz",			"FCCAnalyses::MCParticle::get_pz(GenKplus)")
			.Define("GenKplus_eta",			"FCCAnalyses::MCParticle::get_eta(GenKplus)")
			.Define("GenKplus_theta",		"FCCAnalyses::MCParticle::get_theta(GenKplus)")
			.Define("GenKplus_phi",			"FCCAnalyses::MCParticle::get_phi(GenKplus)")
			.Define("GenKplus_charge",		"FCCAnalyses::MCParticle::get_charge(GenKplus)")
			.Define("GenKplus_tlv",			"FCCAnalyses::ZHfunctions::build_p4(GenKplus_px, GenKplus_py, GenKplus_pz, GenKplus_e)")
			.Define("GenKplus_tlv_mass",	"FCCAnalyses::ZHfunctions::get_mass_tlv(GenKplus_tlv)")
			.Define("GenKplus_vertex_x",	"FCCAnalyses::MCParticle::get_vertex_x(GenKplus)")
			.Define("GenKplus_vertex_y",	"FCCAnalyses::MCParticle::get_vertex_y(GenKplus)")
			.Define("GenKplus_vertex_z",	"FCCAnalyses::MCParticle::get_vertex_z(GenKplus)")
			.Define("GenKplusIP_p4",		"TLorentzVector(GenKplus_vertex_x.at(0), GenKplus_vertex_y.at(0), GenKplus_vertex_z.at(0), 0.)")
			
			### GEN HIGGS ###
   			.Define("GenHiggs",				"FCCAnalyses::MCParticle::sel_pdgID(25, false)(Particle)")
			
			### GEN IP ###
   			.Define("GenLeptonIP_p4",		"TLorentzVector(FCCAnalyses::MCParticle::get_vertex_x(GenHiggs).at(0), FCCAnalyses::MCParticle::get_vertex_y(GenHiggs).at(0), FCCAnalyses::MCParticle::get_vertex_z(GenHiggs).at(0), 0.)")
			.Define("GenIP_Lxyz",			"(GenKplusIP_p4.Vect() - GenLeptonIP_p4.Vect()).Mag()")

			### GEN SCALAR VERTEX ###
			.Define("GenKplus_vtx0",		"TVector3(GenKplus_vertex_x.at(0), GenKplus_vertex_y.at(0), GenKplus_vertex_z.at(0))")
			.Define("GenKplus_vtx1",		"TVector3(GenKplus_vertex_x.at(1), GenKplus_vertex_y.at(1), GenKplus_vertex_z.at(1))")
			.Define("GenKplus_vtx2",		"TVector3(GenKplus_vertex_x.at(2), GenKplus_vertex_y.at(2), GenKplus_vertex_z.at(2))")
			.Define("GenKplus_vtx3",		"TVector3(GenKplus_vertex_x.at(3), GenKplus_vertex_y.at(3), GenKplus_vertex_z.at(3))")
			.Define("Gen_dv_01",			"(GenKplus_vtx0-GenKplus_vtx1).Mag()")
			.Define("Gen_dv_02",			"(GenKplus_vtx0-GenKplus_vtx2).Mag()")
			.Define("Gen_dv_03",			"(GenKplus_vtx0-GenKplus_vtx3).Mag()")
			.Define("GenScalar0_KaonIdx",	"(Gen_dv_01<=Gen_dv_02 && Gen_dv_01<=Gen_dv_03) ? ROOT::RVecI{0,1} : (Gen_dv_02<=Gen_dv_03 ? ROOT::RVecI{0,2} : ROOT::RVecI{0,3})")
			.Define("GenScalar1_KaonIdx",	"(Gen_dv_01<=Gen_dv_02 && Gen_dv_01<=Gen_dv_03) ? ROOT::RVecI{2,3} : (Gen_dv_02<=Gen_dv_03 ? ROOT::RVecI{1,3} : ROOT::RVecI{1,2})")
			.Define("Gen_scalar0",			"GenKplus_tlv.at(GenScalar0_KaonIdx.at(0)) + GenKplus_tlv.at(GenScalar0_KaonIdx.at(1))")
			.Define("Gen_scalar1",			"GenKplus_tlv.at(GenScalar1_KaonIdx.at(0)) + GenKplus_tlv.at(GenScalar1_KaonIdx.at(1))")
			.Define("Gen_scalar0_m",		"Gen_scalar0.M()")
			.Define("Gen_scalar0_pt",		"Gen_scalar0.Pt()")
			.Define("Gen_scalar1_m",		"Gen_scalar1.M()")
			.Define("Gen_scalar1_pt",		"Gen_scalar1.Pt()")
			.Define("GenScalar0_vertex_x",	"GenKplus_vertex_x.at(GenScalar0_KaonIdx.at(0))")
			.Define("GenScalar0_vertex_y",	"GenKplus_vertex_y.at(GenScalar0_KaonIdx.at(0))")
			.Define("GenScalar0_vertex_z",	"GenKplus_vertex_z.at(GenScalar0_KaonIdx.at(0))")
			.Define("GenScalar1_vertex_x",	"GenKplus_vertex_x.at(GenScalar1_KaonIdx.at(0))")
			.Define("GenScalar1_vertex_y",	"GenKplus_vertex_y.at(GenScalar1_KaonIdx.at(0))")
			.Define("GenScalar1_vertex_z",	"GenKplus_vertex_z.at(GenScalar1_KaonIdx.at(0))")
			.Define("GenScalar0Vertex_p4",	"TLorentzVector(GenScalar0_vertex_x, GenScalar0_vertex_y, GenScalar0_vertex_z, 0.)")
			.Define("GenScalar1Vertex_p4",	"TLorentzVector(GenScalar1_vertex_x, GenScalar1_vertex_y, GenScalar1_vertex_z, 0.)")
			.Define("GenScalar0_Lxyz",		"(GenScalar0Vertex_p4.Vect() - GenLeptonIP_p4.Vect()).Mag()")
			.Define("GenScalar1_Lxyz",		"(GenScalar1Vertex_p4.Vect() - GenLeptonIP_p4.Vect()).Mag()")

			### RECO KAONS ###
			.Define("Cands",				"ReconstructedParticle::remove(ReconstructedParticles, RecoElectrons)")
			.Define("Candidates",			"ReconstructedParticle::remove(Cands, RecoMuons)")
			.Define("RecoKplus",			"auto v = ReconstructedParticle::sel_charge(1, true)(Candidates); return ROOT::VecOps::Take(v, ROOT::VecOps::Argsort(-ReconstructedParticle::get_pt(v)));")
			.Define("n_RecoKplus",			"ReconstructedParticle::get_n(RecoKplus)")
			.Define("RecoKplus_mass",		"ReconstructedParticle::get_mass(RecoKplus)")
			.Define("RecoKplus_charge",		"ReconstructedParticle::get_charge(RecoKplus)")
			.Define("RecoKplus_e",			"ReconstructedParticle::get_e(RecoKplus)")
			.Define("RecoKplus_p",			"ReconstructedParticle::get_p(RecoKplus)")
			.Define("RecoKplus_pt",			"ReconstructedParticle::get_pt(RecoKplus)")
			.Define("RecoKplus_px",			"ReconstructedParticle::get_px(RecoKplus)")
			.Define("RecoKplus_py",			"ReconstructedParticle::get_py(RecoKplus)")
			.Define("RecoKplus_pz",			"ReconstructedParticle::get_pz(RecoKplus)")
			.Define("RecoKplus_eta",		"ReconstructedParticle::get_eta(RecoKplus)")
			.Define("RecoKplus_theta",		"ReconstructedParticle::get_theta(RecoKplus)")
			.Define("RecoKplus_phi",		"ReconstructedParticle::get_phi(RecoKplus)")
			.Define("RecoKplus_tlv",		"FCCAnalyses::ZHfunctions::build_p4(RecoKplus_px, RecoKplus_py, RecoKplus_pz, RecoKplus_e)")
			.Define("RecoKplus_tlv_mass",	"FCCAnalyses::ZHfunctions::get_mass_tlv(RecoKplus_tlv)")
			# kaon identification (mass window). RecoKplus is already pT ordered
			.Define("RecoKaon_mask",				"RecoKplus_tlv_mass>0.4 && RecoKplus_tlv_mass<0.6")
			.Define("RecoKplus_MassCut",			"RecoKplus_tlv[RecoKaon_mask]")
			.Define("RecoKplus_MassCut_pt",			"FCCAnalyses::ZHfunctions::get_pt_tlv(RecoKplus_MassCut)")
			.Define("RecoKplus_MassCut_charge",		"RecoKplus_charge[RecoKaon_mask]")
			.Define("RecoKplus_TrackSel",			"RecoKplus[RecoKaon_mask]")
			.Define("RecoKplusTrack",				"ReconstructedParticle2Track::getRP2TRK(RecoKplus_TrackSel, _EFlowTrack_trackStates)")
			.Define("RecoKplusTrack_absD0",			"return abs(ReconstructedParticle2Track::getRP2TRK_D0(RecoKplus_TrackSel,_EFlowTrack_trackStates))")
			.Define("RecoKplusTrack_absZ0",			"return abs(ReconstructedParticle2Track::getRP2TRK_Z0(RecoKplus_TrackSel,_EFlowTrack_trackStates))")
			.Define("RecoKplusTrack_absD0sig",		"return abs(ReconstructedParticle2Track::getRP2TRK_D0_sig(RecoKplus_TrackSel,_EFlowTrack_trackStates))")
			.Define("RecoKplusTrack_absZ0sig",		"return abs(ReconstructedParticle2Track::getRP2TRK_Z0_sig(RecoKplus_TrackSel,_EFlowTrack_trackStates))")
			.Define("RecoKplusTrack_D0cov",			"ReconstructedParticle2Track::getRP2TRK_D0_cov(RecoKplus_TrackSel,_EFlowTrack_trackStates)")
			.Define("RecoKplusTrack_Z0cov",			"ReconstructedParticle2Track::getRP2TRK_Z0_cov(RecoKplus_TrackSel,_EFlowTrack_trackStates)")

			### KAON SELECTION ###
			# exactly 4 kaons in the event, total charge 0, each with pT > 1 GeV
			.Filter("RecoKplus_MassCut.size()==4 && Sum(RecoKplus_MassCut_charge)==0 && All(RecoKplus_MassCut_pt>1.0)")

			### Z SELECTION ###
			.Define("Rest",				"ReconstructedParticle::remove(ReconstructedParticles, RecoKplus_TrackSel)")
			.Define("n_RestCh",			"ReconstructedParticle::get_n(ReconstructedParticle::sel_charge(1, true)(Rest))")
			.Define("Rest_p4",			"TLorentzVector(Sum(ReconstructedParticle::get_px(Rest)), Sum(ReconstructedParticle::get_py(Rest)), Sum(ReconstructedParticle::get_pz(Rest)), Sum(ReconstructedParticle::get_e(Rest)))")
			.Define("RestCh_charge",	"ReconstructedParticle::get_charge(ReconstructedParticle::sel_charge(1, true)(Rest))")
   			.Define("Miss_p4",			"TLorentzVector(0.,0.,0.,240.) - Rest_p4 - RecoKplus_MassCut.at(0) - RecoKplus_MassCut.at(1) - RecoKplus_MassCut.at(2) - RecoKplus_MassCut.at(3)")
			.Define("is_ll",			"(n_RecoElectrons==2 && n_RecoMuons==0 && Sum(RecoElectron_charge)==0) || (n_RecoMuons==2 && n_RecoElectrons==0 && Sum(RecoMuon_charge)==0)")
			.Define("is_nunu",			"!is_ll && n_RestCh==0")
			.Define("is_qq",			"!is_ll && n_RestCh>=7 && Sum(RestCh_charge)==0")
			.Define("is_tautau",		"!is_ll && n_RestCh>=2 && n_RestCh<=6 && Sum(RestCh_charge)==0")
			
			# FINAL STATE SELECTION
   			.Filter("is_ll || is_nunu || is_qq || is_tautau")
      
			### JETS (exclusive Durham kt) ###
			.Define("Rest_px",			"ReconstructedParticle::get_px(Rest)")
			.Define("Rest_py",			"ReconstructedParticle::get_py(Rest)")
			.Define("Rest_pz",			"ReconstructedParticle::get_pz(Rest)")
			.Define("Rest_e",			"ReconstructedParticle::get_e(Rest)")
			.Define("pseudo_jets",		"is_qq ? JetClusteringUtils::set_pseudoJets(Rest_px, Rest_py, Rest_pz, Rest_e) : std::vector<fastjet::PseudoJet>{}")
			.Define("jet_clustering",	"JetClustering::clustering_ee_kt(2, 2, 0, 0)(pseudo_jets)")
			.Define("jets",				"JetClusteringUtils::get_pseudoJets(jet_clustering)")
			.Define("n_Jets",			"int(jets.size())")
			.Define("Jet_e",			"JetClusteringUtils::get_e(jets)")
			.Define("Jet_p",			"JetClusteringUtils::get_p(jets)")
			.Define("Jet_pt",			"JetClusteringUtils::get_pt(jets)")
			.Define("Jet_px",			"JetClusteringUtils::get_px(jets)")
			.Define("Jet_py",			"JetClusteringUtils::get_py(jets)")
			.Define("Jet_pz",			"JetClusteringUtils::get_pz(jets)")
			.Define("Jet_eta",			"JetClusteringUtils::get_eta(jets)")
			.Define("Jet_theta",		"JetClusteringUtils::get_theta(jets)")
			.Define("Jet_phi",			"JetClusteringUtils::get_phi(jets)")
			.Define("Jet_mass",			"JetClusteringUtils::get_m(jets)")

			### VERTEX RECONSTRUCTION ###
			.Define("RecoLeptonIP_p4",				"if (is_ll) { auto v = VertexingUtils::get_VertexData(VertexFitterSimple::VertexFitter_Tk(1, RecoLeptonTrack, true, 4.5, 20e-3, 300)); return TLorentzVector(v.position.x, v.position.y, v.position.z, 0.); } return TLorentzVector(0.,0.,0.,0.);")
			.Define("RecoLeptonIP_px",				"RecoLeptonIP_p4.Px()")
			.Define("RecoLeptonIP_py",				"RecoLeptonIP_p4.Py()")
			.Define("RecoLeptonIP_pz",				"RecoLeptonIP_p4.Pz()")
			.Define("RecoDecayVertexObjectKplus",	"VertexFitterSimple::VertexFitter_Tk(2, RecoKplusTrack)")
			.Define("RecoDecayVertexKplus",			"VertexingUtils::get_VertexData(RecoDecayVertexObjectKplus)")
			.Define("RecoKplusIP_p4",				"TLorentzVector(RecoDecayVertexKplus.position.x, RecoDecayVertexKplus.position.y, RecoDecayVertexKplus.position.z, 0.)")
			.Define("RecoKplusIP_px",				"RecoKplusIP_p4.Px()")
			.Define("RecoKplusIP_py",				"RecoKplusIP_p4.Py()")
			.Define("RecoKplusIP_pz",				"RecoKplusIP_p4.Pz()")
			.Define("RecoIP_Lxyz",					"(RecoKplusIP_p4.Vect() - RecoLeptonIP_p4.Vect()).Mag()")

			### INDIVIDUAL KAONS ###
			.Define("Kplus_0",			"RecoKplus_MassCut.at(0)")
			.Define("Kplus_1",			"RecoKplus_MassCut.at(1)")
			.Define("Kplus_2",			"RecoKplus_MassCut.at(2)")
			.Define("Kplus_3",			"RecoKplus_MassCut.at(3)")
			.Define("Kplus_0_m",		"Kplus_0.M()")
			.Define("Kplus_0_e",		"Kplus_0.E()")
			.Define("Kplus_0_p",		"Kplus_0.P()")
			.Define("Kplus_0_pt",		"Kplus_0.Pt()")
			.Define("Kplus_0_px",		"Kplus_0.Px()")
			.Define("Kplus_0_py",		"Kplus_0.Py()")
			.Define("Kplus_0_pz",		"Kplus_0.Pz()")
			.Define("Kplus_0_eta",		"Kplus_0.Eta()")
			.Define("Kplus_0_phi",		"Kplus_0.Phi()")
			.Define("Kplus_0_theta",	"Kplus_0.Theta()")

			.Define("Kplus_1_m",	"Kplus_1.M()")
			.Define("Kplus_1_e",	"Kplus_1.E()")
			.Define("Kplus_1_p",	"Kplus_1.P()")
			.Define("Kplus_1_pt",	"Kplus_1.Pt()")
			.Define("Kplus_1_px",	"Kplus_1.Px()")
			.Define("Kplus_1_py",	"Kplus_1.Py()")
			.Define("Kplus_1_pz",	"Kplus_1.Pz()")
			.Define("Kplus_1_eta",	"Kplus_1.Eta()")
			.Define("Kplus_1_phi",	"Kplus_1.Phi()")

			.Define("Kplus_2_m",	"Kplus_2.M()")
			.Define("Kplus_2_e",	"Kplus_2.E()")
			.Define("Kplus_2_p",	"Kplus_2.P()")
			.Define("Kplus_2_pt",	"Kplus_2.Pt()")
			.Define("Kplus_2_px",	"Kplus_2.Px()")
			.Define("Kplus_2_py",	"Kplus_2.Py()")
			.Define("Kplus_2_pz",	"Kplus_2.Pz()")
			.Define("Kplus_2_eta",	"Kplus_2.Eta()")
			.Define("Kplus_2_phi",	"Kplus_2.Phi()")

			.Define("Kplus_3_m",	"Kplus_3.M()")
			.Define("Kplus_3_e",	"Kplus_3.E()")
			.Define("Kplus_3_p",	"Kplus_3.P()")
			.Define("Kplus_3_pt",	"Kplus_3.Pt()")
			.Define("Kplus_3_px",	"Kplus_3.Px()")
			.Define("Kplus_3_py",	"Kplus_3.Py()")
			.Define("Kplus_3_pz",	"Kplus_3.Pz()")
			.Define("Kplus_3_eta",	"Kplus_3.Eta()")
			.Define("Kplus_3_phi",	"Kplus_3.Phi()")

			### SCALAR CANDIDATES ###
			.Define("s1_12",			"Kplus_0 + Kplus_1")
			.Define("s2_12",			"Kplus_2 + Kplus_3")
			.Define("s1_13",			"Kplus_0 + Kplus_2")
			.Define("s2_13",			"Kplus_1 + Kplus_3")
			.Define("s1_14",			"Kplus_0 + Kplus_3")
			.Define("s2_14",			"Kplus_1 + Kplus_2")
			.Define("valid_12",			"(RecoKplus_MassCut_charge.at(0)+RecoKplus_MassCut_charge.at(1))==0")
			.Define("valid_13",			"(RecoKplus_MassCut_charge.at(0)+RecoKplus_MassCut_charge.at(2))==0")
			.Define("valid_14",			"(RecoKplus_MassCut_charge.at(0)+RecoKplus_MassCut_charge.at(3))==0")
			.Define("dm_12",			"valid_12 ? abs(s1_12.M() - s2_12.M()) : 1e9")
			.Define("dm_13",			"valid_13 ? abs(s1_13.M() - s2_13.M()) : 1e9")
			.Define("dm_14",			"valid_14 ? abs(s1_14.M() - s2_14.M()) : 1e9")
			.Define("mass_diff_min",	"std::min({dm_12, dm_13, dm_14})")
			.Define("scalarA",			"mass_diff_min==dm_12 ? s1_12 : (mass_diff_min==dm_13 ? s1_13 : s1_14)")
			.Define("scalarB",			"mass_diff_min==dm_12 ? s2_12 : (mass_diff_min==dm_13 ? s2_13 : s2_14)")
			.Define("idxA",				"mass_diff_min==dm_12 ? ROOT::RVecI{0,1} : (mass_diff_min==dm_13 ? ROOT::RVecI{0,2} : ROOT::RVecI{0,3})")
			.Define("idxB",				"mass_diff_min==dm_12 ? ROOT::RVecI{2,3} : (mass_diff_min==dm_13 ? ROOT::RVecI{1,3} : ROOT::RVecI{1,2})")
			# order by pT (0 = leading, 1 = subleading)
			.Define("swapScalar",			"scalarB.Pt() > scalarA.Pt()")
			.Define("scalar_0",				"swapScalar ? scalarB : scalarA")
			.Define("scalar_1",				"swapScalar ? scalarA : scalarB")
			.Define("RecoScalar0_KaonIdx",	"swapScalar ? idxB : idxA")
			.Define("RecoScalar1_KaonIdx",	"swapScalar ? idxA : idxB")
			
   			.Define("scalar_0_m",			"scalar_0.M()")
			.Define("scalar_0_e",			"scalar_0.E()")
			.Define("scalar_0_p",			"scalar_0.P()")
			.Define("scalar_0_pt",			"scalar_0.Pt()")
			.Define("scalar_0_px",			"scalar_0.Px()")
			.Define("scalar_0_py",			"scalar_0.Py()")
			.Define("scalar_0_pz",			"scalar_0.Pz()")
			.Define("scalar_0_eta",			"scalar_0.Eta()")
			.Define("scalar_0_phi",			"scalar_0.Phi()")
			.Define("scalar_0_theta",		"scalar_0.Theta()")

			.Define("scalar_1_m",	"scalar_1.M()")
			.Define("scalar_1_e",	"scalar_1.E()")
			.Define("scalar_1_p",	"scalar_1.P()")
			.Define("scalar_1_pt",	"scalar_1.Pt()")
			.Define("scalar_1_px",	"scalar_1.Px()")
			.Define("scalar_1_py",	"scalar_1.Py()")
			.Define("scalar_1_pz",	"scalar_1.Pz()")
			.Define("scalar_1_eta",	"scalar_1.Eta()")
			.Define("scalar_1_phi",	"scalar_1.Phi()")

			.Define("RecoKplus_TrackSel_scalar0",	"ROOT::VecOps::Take(RecoKplus_TrackSel, RecoScalar0_KaonIdx)")
			.Define("RecoKplus_TrackSel_scalar1",	"ROOT::VecOps::Take(RecoKplus_TrackSel, RecoScalar1_KaonIdx)")
			.Define("RecoKplusTrack_scalar0",		"ReconstructedParticle2Track::getRP2TRK(RecoKplus_TrackSel_scalar0, _EFlowTrack_trackStates)")
			.Define("RecoKplusTrack_scalar1",		"ReconstructedParticle2Track::getRP2TRK(RecoKplus_TrackSel_scalar1, _EFlowTrack_trackStates)")
			.Define("RecoDecayVertexObjectScalar0", "VertexFitterSimple::VertexFitter_Tk(2, RecoKplusTrack_scalar0)")
			.Define("RecoDecayVertexObjectScalar1", "VertexFitterSimple::VertexFitter_Tk(2, RecoKplusTrack_scalar1)")
			.Define("RecoDecayVertexScalar0",		"VertexingUtils::get_VertexData(RecoDecayVertexObjectScalar0)")
			.Define("RecoDecayVertexScalar1",		"VertexingUtils::get_VertexData(RecoDecayVertexObjectScalar1)")
			.Define("RecoScalar0Vertex_x",			"RecoDecayVertexScalar0.position.x")
			.Define("RecoScalar0Vertex_y",			"RecoDecayVertexScalar0.position.y")
			.Define("RecoScalar0Vertex_z",			"RecoDecayVertexScalar0.position.z")
			.Define("RecoScalar1Vertex_x",			"RecoDecayVertexScalar1.position.x")
			.Define("RecoScalar1Vertex_y",			"RecoDecayVertexScalar1.position.y")
			.Define("RecoScalar1Vertex_z",			"RecoDecayVertexScalar1.position.z")
			.Define("RecoScalar0Vertex_p4",			"TLorentzVector(RecoScalar0Vertex_x, RecoScalar0Vertex_y, RecoScalar0Vertex_z, 0.)")
			.Define("RecoScalar1Vertex_p4",			"TLorentzVector(RecoScalar1Vertex_x, RecoScalar1Vertex_y, RecoScalar1Vertex_z, 0.)")
			.Define("RecoScalar0_Lxyz",				"(RecoScalar0Vertex_p4.Vect() - RecoLeptonIP_p4.Vect()).Mag()")
			.Define("RecoScalar1_Lxyz",				"(RecoScalar1Vertex_p4.Vect() - RecoLeptonIP_p4.Vect()).Mag()")

			### HIGGS RECONSTRUCTION ###
			.Define("RecoHiggs",		"Kplus_0 + Kplus_1 + Kplus_2 + Kplus_3")
			.Define("RecoHiggs_mass",	"RecoHiggs.M()")
			.Define("RecoHiggs_e",		"RecoHiggs.E()")
			.Define("RecoHiggs_p",		"RecoHiggs.P()")
			.Define("RecoHiggs_pt",		"RecoHiggs.Pt()")
			.Define("RecoHiggs_px",		"RecoHiggs.Px()")
			.Define("RecoHiggs_py",		"RecoHiggs.Py()")
			.Define("RecoHiggs_pz",		"RecoHiggs.Pz()")
			.Define("RecoHiggs_eta",	"RecoHiggs.Eta()")
			.Define("RecoHiggs_phi",	"RecoHiggs.Phi()")
			.Define("RecoHiggs_theta",	"RecoHiggs.Theta()")

			### Z RECONSTRUCTION (leading and subleading lepton) ###
			.Define("Lepton_0",		"n_RecoLeptons>=2 ? TLorentzVector(RecoLepton_px.at(0), RecoLepton_py.at(0), RecoLepton_pz.at(0), RecoLepton_e.at(0)) : TLorentzVector()")
			.Define("Lepton_1",		"n_RecoLeptons>=2 ? TLorentzVector(RecoLepton_px.at(1), RecoLepton_py.at(1), RecoLepton_pz.at(1), RecoLepton_e.at(1)) : TLorentzVector()")
			.Define("Lepton_0_m",	"Lepton_0.M()")
			.Define("Lepton_0_e",	"Lepton_0.E()")
			.Define("Lepton_0_p",	"Lepton_0.P()")
			.Define("Lepton_0_pt",	"Lepton_0.Pt()")
			.Define("Lepton_0_px",	"Lepton_0.Px()")
			.Define("Lepton_0_py",	"Lepton_0.Py()")
			.Define("Lepton_0_pz",	"Lepton_0.Pz()")
			.Define("Lepton_0_eta", "Lepton_0.Eta()")
			.Define("Lepton_0_phi", "Lepton_0.Phi()")

			.Define("Lepton_1_m",	"Lepton_1.M()")
			.Define("Lepton_1_e",	"Lepton_1.E()")
			.Define("Lepton_1_p",	"Lepton_1.P()")
			.Define("Lepton_1_pt",	"Lepton_1.Pt()")
			.Define("Lepton_1_px",	"Lepton_1.Px()")
			.Define("Lepton_1_py",	"Lepton_1.Py()")
			.Define("Lepton_1_pz",	"Lepton_1.Pz()")
			.Define("Lepton_1_eta", "Lepton_1.Eta()")
			.Define("Lepton_1_phi", "Lepton_1.Phi()")

			.Define("RecoZ",		"is_ll ? Lepton_0 + Lepton_1 : (is_nunu ? Miss_p4 : Rest_p4)")
			.Define("RecoZ_mass",	"RecoZ.M()")
			.Define("RecoZ_e",		"RecoZ.E()")
			.Define("RecoZ_p",		"RecoZ.P()")
			.Define("RecoZ_pt",		"RecoZ.Pt()")
			.Define("RecoZ_px",		"RecoZ.Px()")
			.Define("RecoZ_py",		"RecoZ.Py()")
			.Define("RecoZ_pz",		"RecoZ.Pz()")
			.Define("RecoZ_eta",	"RecoZ.Eta()")
			.Define("RecoZ_phi",	"RecoZ.Phi()")
			.Define("RecoZ_theta",	"RecoZ.Theta()")

			### MISSING ENERGY ###
			.Define("RecoEmiss",		"FCCAnalyses::ZHfunctions::missingEnergy(240., ReconstructedParticles)")
			.Define("RecoEmiss_px", 	"RecoEmiss[0].momentum.x")
			.Define("RecoEmiss_py", 	"RecoEmiss[0].momentum.y")
			.Define("RecoEmiss_pz", 	"RecoEmiss[0].momentum.z")
			.Define("RecoEmiss_pt", 	"return sqrt(RecoEmiss_px*RecoEmiss_px + RecoEmiss_py*RecoEmiss_py)")
			.Define("RecoEmiss_p",		"return sqrt(RecoEmiss_px*RecoEmiss_px + RecoEmiss_py*RecoEmiss_py + RecoEmiss_pz*RecoEmiss_pz)")
			.Define("RecoEmiss_e",		"RecoEmiss[0].energy")
			.Define("RecoEmiss_mass",	"RecoEmiss[0].mass")
		)
		return df2

	# Mandatory: output function, returns the branch list as a python list
	def output():
		branchList = [
			"FSGenNonLepParticles_PID",
			"FSGenNonLepParticles_mass",
			"FSGenNonLepParticles_tlv_mass",
			"n_GenKplus",
			"GenKplus_tlv_mass",
			"GenKplus_e",
			"GenKplus_p",
			"GenKplus_pt",
			"GenKplus_px",
			"GenKplus_py",
			"GenKplus_pz",
			"GenKplus_eta",
			"GenKplus_theta",
			"GenKplus_phi",
			"GenKplus_mass",
			"GenKplus_charge",
			"GenKplus_vertex_x",
			"GenKplus_vertex_y",
			"GenKplus_vertex_z",
			"GenPhoton_PID",
			"FSGenPhoton",
			"n_FSGenPhoton",
			"FSGenPhoton_e",
			"FSGenPhoton_p",
			"FSGenPhoton_pt",
			"FSGenPhoton_px",
			"FSGenPhoton_py",
			"FSGenPhoton_pz",
			"FSGenPhoton_eta",
			"FSGenPhoton_theta",
			"FSGenPhoton_phi",
			"GenElectron_PID",
			"FSGenElectron",
			"n_FSGenElectron",
			"FSGenElectron_e",
			"FSGenElectron_p",
			"FSGenElectron_pt",
			"FSGenElectron_px",
			"FSGenElectron_py",
			"FSGenElectron_pz",
			"FSGenElectron_eta",
			"FSGenElectron_theta",
			"FSGenElectron_phi",
			"FSGenElectron_mass",
			"FSGenElectron_charge",
			"GenMuon_PID",
			"FSGenMuon",
			"n_FSGenMuon",
			"FSGenMuon_e",
			"FSGenMuon_p",
			"FSGenMuon_pt",
			"FSGenMuon_px",
			"FSGenMuon_py",
			"FSGenMuon_pz",
			"FSGenMuon_eta",
			"FSGenMuon_theta",
			"FSGenMuon_phi",
			"FSGenMuon_mass",
			"FSGenMuon_charge",
			"GenKplusIP_p4",
			"GenLeptonIP_p4",
			"GenIP_Lxyz",
			"Gen_scalar0_m",
			"Gen_scalar0_pt",
			"GenScalar0_Lxyz",
			"GenScalar0_vertex_x",
			"GenScalar0_vertex_y",
			"GenScalar0_vertex_z",
			"Gen_scalar1_m",
			"Gen_scalar1_pt",
			"GenScalar1_Lxyz",
			"GenScalar1_vertex_x",
			"GenScalar1_vertex_y",
			"GenScalar1_vertex_z",
			"n_RecoKplus",
			"RecoKplus_tlv_mass",
			"RecoKplusTrack",
			"RecoKplus_e",
			"RecoKplus_p",
			"RecoKplus_pt",
			"RecoKplus_px",
			"RecoKplus_py",
			"RecoKplus_pz",
			"RecoKplus_eta",
			"RecoKplus_theta",
			"RecoKplus_phi",
			"RecoKplus_mass",
			"RecoKplus_charge",
			"RecoKplusTrack_absD0",
			"RecoKplusTrack_absZ0",
			"RecoKplusTrack_absD0sig",
			"RecoKplusTrack_absZ0sig",
			"RecoKplusTrack_D0cov",
			"RecoKplusTrack_Z0cov",
			"n_RecoPhotons",
			"RecoPhoton_e",
			"RecoPhoton_p",
			"RecoPhoton_pt",
			"RecoPhoton_px",
			"RecoPhoton_py",
			"RecoPhoton_pz",
			"RecoPhoton_eta",
			"RecoPhoton_theta",
			"RecoPhoton_phi",
			"RecoPhoton_charge",
			"n_RecoLeptons",
			"RecoLepton_e",
			"RecoLepton_p",
			"RecoLepton_pt",
			"RecoLepton_px",
			"RecoLepton_py",
			"RecoLepton_pz",
			"RecoLepton_eta",
			"RecoLepton_theta",
			"RecoLepton_phi",
			"RecoLepton_mass",
			"RecoLepton_charge",
			"RecoLeptonTrack_absD0",
			"RecoLeptonTrack_absZ0",
			"RecoLeptonTrack_absD0sig",
			"RecoLeptonTrack_absZ0sig",
			"RecoLeptonTrack_D0cov",
			"RecoLeptonTrack_Z0cov",
			"n_RecoElectrons",
			"RecoElectron_e",
			"RecoElectron_p",
			"RecoElectron_pt",
			"RecoElectron_px",
			"RecoElectron_py",
			"RecoElectron_pz",
			"RecoElectron_eta",
			"RecoElectron_theta",
			"RecoElectron_phi",
			"RecoElectron_mass",
			"RecoElectron_charge",
			"RecoElectronTrack_absD0",
			"RecoElectronTrack_absZ0",
			"RecoElectronTrack_absD0sig",
			"RecoElectronTrack_absZ0sig",
			"RecoElectronTrack_D0cov",
			"RecoElectronTrack_Z0cov",
			"n_RecoMuons",
			"RecoMuon_e",
			"RecoMuon_p",
			"RecoMuon_pt",
			"RecoMuon_px",
			"RecoMuon_py",
			"RecoMuon_pz",
			"RecoMuon_eta",
			"RecoMuon_theta",
			"RecoMuon_phi",
			"RecoMuon_mass",
			"RecoMuon_charge",
			"RecoMuonTrack_absD0",
			"RecoMuonTrack_absZ0",
			"RecoMuonTrack_absD0sig",
			"RecoMuonTrack_absZ0sig",
			"RecoMuonTrack_D0cov",
			"RecoMuonTrack_Z0cov",
			"RecoHiggs_mass",
			"RecoHiggs_e",
			"RecoHiggs_p",
			"RecoHiggs_pt",
			"RecoHiggs_px",
			"RecoHiggs_py",
			"RecoHiggs_pz",
			"RecoHiggs_eta",
			"RecoHiggs_phi",
			"RecoHiggs_theta",
			"RecoZ_mass",
			"RecoZ_e",
			"RecoZ_p",
			"RecoZ_pt",
			"RecoZ_px",
			"RecoZ_py",
			"RecoZ_pz",
			"RecoZ_eta",
			"RecoZ_phi",
			"RecoZ_theta",
			"Kplus_0_m",
			"Kplus_0_e",
			"Kplus_0_p",
			"Kplus_0_pt",
			"Kplus_0_px",
			"Kplus_0_py",
			"Kplus_0_pz",
			"Kplus_0_eta",
			"Kplus_0_phi",
			"Kplus_1_m",
			"Kplus_1_e",
			"Kplus_1_p",
			"Kplus_1_pt",
			"Kplus_1_px",
			"Kplus_1_py",
			"Kplus_1_pz",
			"Kplus_1_eta",
			"Kplus_1_phi",
			"Kplus_2_m",
			"Kplus_2_e",
			"Kplus_2_p",
			"Kplus_2_pt",
			"Kplus_2_px",
			"Kplus_2_py",
			"Kplus_2_pz",
			"Kplus_2_eta",
			"Kplus_2_phi",
			"Kplus_3_m",
			"Kplus_3_e",
			"Kplus_3_p",
			"Kplus_3_pt",
			"Kplus_3_px",
			"Kplus_3_py",
			"Kplus_3_pz",
			"Kplus_3_eta",
			"Kplus_3_phi",
			"Lepton_0_m",
			"Lepton_0_e",
			"Lepton_0_p",
			"Lepton_0_pt",
			"Lepton_0_px",
			"Lepton_0_py",
			"Lepton_0_pz",
			"Lepton_0_eta",
			"Lepton_0_phi",
			"scalar_0_m",
			"scalar_0_e",
			"scalar_0_p",
			"scalar_0_pt",
			"scalar_0_px",
			"scalar_0_py",
			"scalar_0_pz",
			"scalar_0_eta",
			"scalar_0_phi",
			"scalar_0_theta",
			"Lepton_1_m",
			"Lepton_1_e",
			"Lepton_1_p",
			"Lepton_1_pt",
			"Lepton_1_px",
			"Lepton_1_py",
			"Lepton_1_pz",
			"Lepton_1_eta",
			"Lepton_1_phi",
			"scalar_1_m",
			"scalar_1_e",
			"scalar_1_p",
			"scalar_1_pt",
			"scalar_1_px",
			"scalar_1_py",
			"scalar_1_pz",
			"scalar_1_eta",
			"scalar_1_phi",
			"dm_12",
			"dm_13",
			"dm_14",
			"mass_diff_min",
			"RecoLeptonIP_p4",
			"RecoLeptonIP_px",
			"RecoLeptonIP_py",
			"RecoLeptonIP_pz",
			"RecoKplusIP_p4",
			"RecoKplusIP_px",
			"RecoKplusIP_py",
			"RecoKplusIP_pz",
			"RecoIP_Lxyz",
			"RecoScalar0Vertex_x",
			"RecoScalar0Vertex_y",
			"RecoScalar0Vertex_z",
			"RecoScalar0_Lxyz",
			"RecoScalar1Vertex_x",
			"RecoScalar1Vertex_y",
			"RecoScalar1Vertex_z",
			"RecoScalar1_Lxyz",
			"RecoEmiss_e",
			"RecoEmiss_mass",
			"RecoEmiss_p",
			"RecoEmiss_pt",
			"RecoEmiss_px",
			"RecoEmiss_py",
			"RecoEmiss_pz",
			"is_ll",
			"is_nunu",
			"is_qq",
			"is_tautau",
			"n_Jets",
			"Jet_e",
			"Jet_p",
			"Jet_pt",
			"Jet_px",
			"Jet_py",
			"Jet_pz",
			"Jet_eta",
			"Jet_theta",
			"Jet_phi",
			"Jet_mass",
		]
		return branchList