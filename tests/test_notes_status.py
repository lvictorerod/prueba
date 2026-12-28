import pathlib, subprocess, sys, tempfile, unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "notes_status.py"

class NotesStatusTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)

    def write(self, name, content):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())

    def run_cli(self, folder=None, *options):
        return subprocess.run([sys.executable, str(SCRIPT), str(folder or self.dir), *options],
                              capture_output=True, text=True)

    def test_counts_by_status_sorted_and_recursive(self):
        self.write("a.md", "---\nstatus: proposed\n---\n")
        self.write("sub/b.md", "---\nstatus: current\n---\n")
        self.write("c.md", "---\nstatus: \"proposed\"\n---\n")
        self.write("d.txt", "---\nstatus: proposed\n---\n")
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, "current: 1\nproposed: 2\n"))

    def test_missing_status_and_status_in_body_count_as_none(self):
        self.write("plain.md", "no frontmatter\n")
        self.write("body.md", "---\ntitle: x\n---\nstatus: approved\n")
        self.write("latin.md", "caf\xe9\n".encode("latin-1"))
        self.assertEqual(self.run_cli().stdout, "(none): 3\n")

    def test_empty_folder_prints_nothing(self):
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_missing_folder_fails(self):
        r = self.run_cli(self.dir / "nope")
        self.assertEqual(r.returncode, 2)
        self.assertIn("not a folder", r.stderr)

    def test_type_counts_only_matching_notes(self):
        self.write("a.md", "---\ntype: idea\nstatus: proposed\n---\n")
        self.write("sub/b.md", "---\r\ntype: \"idea\"\r\n---\r\n")
        self.write("c.md", "---\ntype: state\nstatus: current\n---\n")
        self.write("d.md", "---\nstatus: current\n---\ntype: idea\n")
        r = self.run_cli(None, "--type", "idea")
        self.assertEqual((r.returncode, r.stdout), (0, "(none): 1\nproposed: 1\n"))

    def test_type_without_matches_prints_nothing(self):
        self.write("a.md", "---\ntype: idea\nstatus: proposed\n---\n")
        r = self.run_cli(None, "--type", "ide")
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_type_without_value_fails_with_usage(self):
        r = self.run_cli(None, "--type")
        self.assertEqual((r.returncode, r.stdout), (2, ""))
        self.assertIn("usage:", r.stderr)

    def test_body_after_empty_frontmatter_is_not_frontmatter(self):
        self.write("a.md", "---\n---\ntype: idea\nstatus: current\n---\n")
        self.assertEqual(self.run_cli(None, "--type", "idea").stdout, "")
        self.assertEqual(self.run_cli().stdout, "(none): 1\n")

    def test_quoted_empty_status_stays_empty(self):
        self.write("a.md", "---\nstatus: \"\"\n---\n")
        self.assertEqual(self.run_cli().stdout, ": 1\n")

if __name__ == "__main__":
    unittest.main()
