import copy
import json
import unittest
from governed_evidence import collect, REQUIRED, PROFILE, ROOT, TOP_CHECKS, UNQUALIFIED, digest

HASH='a'*64

def fixture(env):
    pins=json.loads((ROOT/'components/execution-runtime.lock.json').read_text())
    suites={name:dict(status='passed',exit_code=0,checks=sorted(required),release_identity=env['release_sha256'],
        binary_sha256=HASH,report_sha256=HASH,cleanup=dict(exit_code=0,timed_out=False,leaked_descendants=0,
            remaining_descendants=0,descendants_observed=5)) for name,required in REQUIRED.items()}
    suites['sync']['exact_installed']=True
    suites['upgrade']['predecessor_identity']=pins['platform']['inventory_sha256']
    suites['identity']['measurements']=dict(idp_disable=dict(acknowledged_deny_monotonic=10,observed_closed_monotonic=12))
    return dict(schema_version=1,status='passed',profile=PROFILE,target='linux-x86_64',
        checks=sorted(TOP_CHECKS),host_capacity=dict(cpu_count=4,memory_bytes=16*1024**3),
        release_identity=env['release_sha256'],archive=env['archive'],source=env['source'],binary_sha256=HASH,
        console_manifest_sha256=env['source']['console']['manifest_sha256'],qualifier_image='sha256:'+HASH,
        network=dict(mode='none',external_attempts=2,external_denials=2),cleanup=dict(leaked_containers=0,remaining_containers=0),
        components=dict(keycloak=json.loads((ROOT/'e2e/native/iam/pins.lock.json').read_text())['keycloak']['image'],
            rootfs_image=pins['rootfs'],rootfs_sha256=HASH,gvisor_inventory_sha256=pins['gvisor']['inventory_sha256'],
            execution_config_sha256=HASH,execution_release_identity=env['release_sha256'],
            execution_pin_sha256=digest(ROOT/'components/execution-runtime.lock.json'),
            installer_template_sha256=digest(ROOT/'install/native/install.sh.in'),
            supervisor_sha256=digest(ROOT/'python/execution/supervisor.py'),workload_sha256=digest(ROOT/'python/execution/workload.py')),
        suites=suites)


class GovernedEvidence(unittest.TestCase):
    def setUp(self):
        self.env=dict(release_sha256=HASH,archive=dict(target='linux-x86_64',version='candidate',sha256=HASH),
                      source=dict(console=dict(manifest_sha256=HASH)))
        self.data=fixture(self.env)

    def test_complete_evidence_is_sanitized(self):
        self.data['private_token']='qualification-private-token'
        self.data['suites']['data']['sql']='qualification-private-token'
        self.data['host_capacity']['private_token']='qualification-private-token'
        self.data['suites']['identity']['measurements']['private_token']='qualification-private-token'
        result=collect(self.data,self.env)
        self.assertEqual(set(result['reports']),{'identity','data','sync','upgrade'})
        self.assertNotIn('qualification-private-token',json.dumps(result))

    def test_the_profile_is_not_qualified_without_its_browser_suite(self):
        # The release collector issues the governed receipt only for 'passed'.
        result=collect(self.data,self.env)
        self.assertEqual(result['status'],'unqualified')
        self.assertEqual(result['unqualified'],UNQUALIFIED)
        self.assertNotIn('browser',REQUIRED)
        for measured in ('revocation_observed_ms','resource_envelope','execution_memory'):
            self.assertNotIn(measured,result)

    def test_a_report_with_a_suite_this_collector_does_not_know_is_rejected(self):
        self.data['suites']['browser']=copy.deepcopy(self.data['suites']['data'])
        with self.assertRaisesRegex(ValueError,'missing governed suite'):collect(self.data,self.env)

    def test_stale_archive_inherited_runtime_partial_or_failed_evidence_is_rejected(self):
        mutations=[
            lambda d:d.update(release_identity='b'*64),
            lambda d:d['suites']['sync'].update(exact_installed=False),
            lambda d:d['suites']['sync']['checks'].clear(),
            lambda d:d['components'].update(execution_release_identity='b'*64),
            lambda d:d['components'].update(gvisor_inventory_sha256='b'*64),
            lambda d:d['components'].update(workload_sha256='b'*64),
            lambda d:d['components'].update(installer_template_sha256='b'*64),
            lambda d:d['suites']['upgrade'].update(binary_sha256='b'*64),
            lambda d:d['suites']['data']['checks'].remove('audit_append_failure_rolls_back_identity_mutation'),
            lambda d:d['suites']['identity'].update(exit_code=1),
            lambda d:d['suites']['identity']['measurements']['idp_disable'].update(observed_closed_monotonic=310),
            lambda d:d['suites']['data']['cleanup'].update(leaked_descendants=1),
            lambda d:d['cleanup'].update(leaked_containers=1),
            lambda d:d['network'].update(mode='bridge'),
            lambda d:d['network'].update(external_denials=1),
            lambda d:d.update(target='macos-arm64'),
            lambda d:d['checks'].remove('installed_private_runtime_preparation_without_downloads'),
            lambda d:d['host_capacity'].update(cpu_count=8),
            lambda d:d['host_capacity'].update(memory_bytes=32*1024**3),
            lambda d:d['suites']['upgrade'].update(predecessor_identity='b'*64),
        ]
        for i,mutate in enumerate(mutations):
            with self.subTest(case=i):
                data=copy.deepcopy(self.data);mutate(data)
                with self.assertRaises(ValueError):collect(data,self.env)

if __name__=='__main__':unittest.main()
