"""Verify current Claude Plugin identity, router and host-dependent contracts."""
import json
from pathlib import Path
from scripts.build_distributions import build_claude_plugin, load_config

ROOT = Path(__file__).resolve().parents[1]

def test_claude_plugin_router_and_contract(tmp_path):
    out = build_claude_plugin(ROOT, load_config(ROOT), tmp_path / 'build', '1.5.0')
    manifest = json.loads((out / '.claude-plugin/plugin.json').read_text())
    assert manifest['name'] == 'repository-fixer'
    assert manifest['version'] == '1.5.0'
    router = (out / 'skills/start/SKILL.md').read_text()
    for sid in ('repository-analysis', 'repository-remediation', 'repository-verification'):
        assert f'/repository-fixer:{sid}' in router
        assert (out / 'skills' / sid / 'SKILL.md').is_file()
    contract = json.loads((out / 'runtime-contract.json').read_text())
    assert contract['runtime_id'] == 'claude_plugin'
    assert contract['adapter']['mode'] == 'claude_plugin'
    assert contract['adapter']['mcp_generated'] is False
    assert contract['adapter']['script_resources']['mcp_required_for_resource_use'] is False
    assert contract['workspace_state']['state']['authority'] == 'workspace_file'
    assert contract['workspace_state']['state']['conversation_fallback'] is False
    assert contract['capabilities']['requirements']['external_tools']['level'] == 'optional'
    assert contract['capabilities']['requirements']['code_execution']['level'] == 'required'
