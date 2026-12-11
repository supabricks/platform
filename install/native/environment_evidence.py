#!/usr/bin/env python3
"""Reject missing, failed or mixed-revision NE06 release evidence."""
import argparse
import hashlib
import json
from pathlib import Path


SUITES = {
    'release-environments': {'qualification.json': 10, 'qualification-kernels.json': 10},
    'release-packages': {'qualification.json': 12},
    'release-environment-lifecycle': {'qualification.json': 8, 'qualification-index.json': 6},
    # The console is being rebuilt. Its browser suites (package controls and
    # the notebook product journey) return with the pages they exercise.
    'release-notebooks': {'notebooks.json': {'runtime': 26}},
    'release-console': {'console.json': 1},
}

MACOS_NETWORK_TRANSITION = dict(predecessor_preparation='outside_network_qualification',
    candidate_policy_entered=True, child_external_tcp_errno=1,
    inherited_external_connections=0, predecessor_processes_stopped=True)


def passed_checks(data, minimum, label):
    assert data.get('status') == 'passed', f'{label}: failed suite'
    assert not data.get('cleanup_failed') and not data.get('errors'), f'{label}: cleanup or browser errors'
    if isinstance(minimum, dict):
        assert all(name in data for name in minimum), f'{label}: missing nested suite'
        return sum(passed_checks(data[name], count, f'{label}/{name}') for name, count in minimum.items())
    assert len(data.get('checks', [])) >= minimum, f'{label}: incomplete checks'
    return len(data['checks'])


def collect(directory, revision):
    result = dict(status='passed', revision=revision, targets={})
    for target in ('linux-x86_64', 'macos-arm64'):
        lifecycle = json.loads((directory / f'release-environment-lifecycle-{target}/qualification.json').read_text())
        assert lifecycle['target'] == target
        assert lifecycle['source']['platform_commit'] == revision
        assert lifecycle['source']['platform_dirty'] is False
        assert lifecycle['archives']['new']['target'] == target
        if target == 'macos-arm64':
            assert lifecycle.get('network_transition') == MACOS_NETWORK_TRANSITION, 'macOS lifecycle: missing candidate isolation boundary'
        identity = lifecycle['release_sha256']
        reports = {}
        for suite, files in SUITES.items():
            for name, minimum in files.items():
                path = directory / f'{suite}-{target}' / name
                data = json.loads(path.read_text())
                checks = passed_checks(data, minimum, str(path))
                assert data['release_sha256'] == identity, f'{path}: mixed release identities'
                reports[str(path.relative_to(directory))] = dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(), checks=checks)
        result['targets'][target] = dict(release_sha256=identity, release_identity=lifecycle['release_identity'],
            archive=lifecycle['archives']['new'], previous=lifecycle['archives']['old'],
            python_version=lifecycle['python_version'], kernel_contract_sha256=lifecycle['kernel_contract_sha256'],
            source=lifecycle['source'], wheels=lifecycle['wheels'], notices=lifecycle['notices'],
            measurements=lifecycle['measurements'], project_bundle=lifecycle['project_bundle'], reports=reports)
        result['targets'][target]['network'] = dict(scope=lifecycle.get('network_evidence'),
            transition=lifecycle.get('network_transition'))
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--revision', required=True)
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    result = collect(args.directory, args.revision)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2) + '\n')
    print('NE06: both targets passed all environment suites with matching final release identities')
