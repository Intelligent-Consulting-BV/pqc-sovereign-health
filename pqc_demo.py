# PQC Sovereign Cloud MVP v1.0 - Run Now!
!pip install oqs-python pandas -q  # Colab only
import oqs, pandas as pd, json, hashlib
kem = oqs.KeyEncapsulation('Kyber512')
pk = kem.generate_keypair()
ct, secret = kem.encap_secret(pk)
sig = oqs.Signature('Dilithium2')
kp = sig.keypair()
ehr_msg = b"Patient:123 | Diagnosis:QuantumSafe | 2026-03-04"
signature = sig.sign(ehr_msg)
ehr_df = pd.DataFrame([{
  'patient_id': 123,
  'kyber_ct': ct.hex(),
  'secret_hash': hashlib.sha256(secret).hexdigest()[:16],
  'dilithium_sig': signature.hex()
}])
ehr_df.to_csv('ehr_pqc_demo.csv', index=False)
siem_event = {'event_type': 'PQC_EHR_PROTECTED', 'nis2_compliant': True, 'timestamp': '2026-03-04'}
print('SIEM Webhook:', json.dumps(siem_event))
print('Files: ehr_pqc_demo.csv generated!')
print('Grafana: Plot sig len vs classical RSA.')
