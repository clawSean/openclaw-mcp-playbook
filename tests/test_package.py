"""Offline regressions: content checks, generated drift and OAuth recipe shape."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / 'kit'
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns('.git', '.private', '__pycache__'))

    def tearDown(self):
        self.temp.cleanup()

    def run_script(self, name, *args):
        return subprocess.run([sys.executable, str(self.root / 'scripts' / name), *args],
                              capture_output=True, text=True)

    def test_clean_package(self):
        self.assertEqual(self.run_script('check.py').returncode, 0)
        self.assertEqual(self.run_script('build.py', '--check').returncode, 0)

    def test_generated_drift_is_detected_and_repaired(self):
        p = self.root / 'examples/consult-clawdia/SKILL.md'
        p.write_text(p.read_text() + '\nAccidental duplicate policy.\n')
        self.assertNotEqual(self.run_script('build.py', '--check').returncode, 0)
        self.assertEqual(self.run_script('build.py').returncode, 0)
        self.assertEqual(self.run_script('build.py', '--check').returncode, 0)

    def test_missing_link_fails(self):
        p = self.root / 'README.md'
        p.write_text(p.read_text() + '\n[missing](docs/does-not-exist.md)\n')
        self.assertNotEqual(self.run_script('check.py').returncode, 0)

    def test_invalid_json_fails(self):
        p = self.root / 'README.md'
        p.write_text(p.read_text() + '\n```json\n{"broken":}\n```\n')
        self.assertNotEqual(self.run_script('check.py').returncode, 0)

    def test_skill_name_must_match_folder(self):
        p = self.root / 'skills/consult-openclaw/SKILL.md'
        p.write_text(p.read_text().replace('name: consult-openclaw', 'name: wrong-name', 1))
        self.assertNotEqual(self.run_script('check.py').returncode, 0)

    def test_private_pilot_identifier_fails(self):
        p = self.root / 'README.md'
        # Synthetic fixture, not a real grant or credential.
        p.write_text(p.read_text() + '\nocr_c_' + 'Z' * 30 + '\n')
        self.assertNotEqual(self.run_script('check.py').returncode, 0)

    def test_example_shares_exact_workflow(self):
        generic = (self.root / 'skills/consult-openclaw/SKILL.md').read_text()
        work = (self.root / 'examples/consult-clawdia/SKILL.md').read_text()
        self.assertEqual(generic.split('## When to consult\n')[1],
                         work.split('## When to consult\n')[1])

    def test_claude_recipe_shape_and_shell_syntax(self):
        doc = (self.root / 'docs/claude-oauth.md').read_text()
        command = doc.split('```sh\n', 1)[1].split('```', 1)[0]
        # Parse only. Never execute this registration recipe in tests.
        result = subprocess.run(['sh', '-n'], input=command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(command.split("--data '", 1)[1].split("'", 1)[0])
        self.assertEqual(payload['redirect_uris'], ['https://claude.ai/api/mcp/auth_callback'])
        self.assertEqual(payload['token_endpoint_auth_method'], 'none')
        self.assertNotIn('client_secret', payload)
        self.assertIn('umask 077', command)
        self.assertIn('--output "$response"', command)
        self.assertNotIn('--retry', command)


if __name__ == '__main__':
    unittest.main()
