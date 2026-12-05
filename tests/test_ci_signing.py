"""CI must never publish a release signed with a silently generated key."""
import base64
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/restore-ci-signing.sh'


class CiSigningTest(unittest.TestCase):
    def restore(self, required='true', key='', properties=''):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        env = dict(os.environ, CI_SIGNING_REQUIRED=required,
                   KEYSTORE_B64=key, KEYSTORE_PROPERTIES=properties)
        result = subprocess.run(['bash', str(SCRIPT)], cwd=directory.name,
                                env=env, text=True, capture_output=True)
        return result, Path(directory.name)

    def test_missing_release_secrets_fail(self):
        result, root = self.restore()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((root / 'keystore/release.keystore').exists())

    def test_pr_without_secrets_can_build(self):
        result, root = self.restore(required='false')
        self.assertEqual(result.returncode, 0)
        self.assertFalse((root / 'keystore').exists())

    def test_partial_secrets_fail_even_for_pr(self):
        result, _ = self.restore(required='false', properties='storePassword=test')
        self.assertNotEqual(result.returncode, 0)

    def test_invalid_base64_fails(self):
        result, _ = self.restore(key='not-base64!', properties='storePassword=test')
        self.assertNotEqual(result.returncode, 0)

    def test_empty_decoded_key_fails(self):
        result, _ = self.restore(key='\n', properties='storePassword=test')
        self.assertNotEqual(result.returncode, 0)

    def test_restore_exact_bytes_without_logging_secrets(self):
        key = b'fake signing material for test only'
        properties = 'storePassword=test-secret\nkeyPassword=test-secret\nkeyAlias=test'
        result, root = self.restore(key=base64.b64encode(key).decode(), properties=properties)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((root / 'keystore/release.keystore').read_bytes(), key)
        self.assertEqual((root / 'keystore/keystore.properties').read_text(), properties + '\n')
        self.assertEqual((root / 'keystore/keystore.properties').stat().st_mode & 0o777, 0o600)
        self.assertNotIn('test-secret', result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
