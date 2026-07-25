from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RepositoryTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            "paper/main.tex",
            "paper/main.pdf",
            "README.md",
            "REPRODUCIBILITY.md",
            "PROVENANCE.md",
            "EXTERNAL_REVIEW.md",
            "CITATION.cff",
            "NOTICE",
            "research/PROOF_LEDGER.md",
            "scripts/build_release_artifacts.py",
            "scripts/update_checksums.py",
            "scripts/verify_checksums.py",
        ]
        for relative in required:
            self.assertTrue((ROOT / relative).is_file(), relative)

    def test_metadata_is_consistent(self) -> None:
        main = (ROOT / "paper/main.tex").read_text(encoding="utf-8")
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        title = (
            "Reflected-Packet Weil Kernels: Zero Expansions, Growth Criteria, "
            "and Infinite Oscillation"
        )
        self.assertIn("Leonard van Hemert", main)
        self.assertIn("Version 1.0.0", main)
        self.assertIn("2026-07-25", cff)
        self.assertIn(title, cff)
        self.assertIn("Version 1.0.0", readme)

    def test_release_builder_uses_frozen_version(self) -> None:
        builder = (
            ROOT / "scripts" / "build_release_artifacts.py"
        ).read_text(encoding="utf-8")
        self.assertIn('VERSION = "v1.0.0"', builder)

    def test_scope_disclaimer_is_prominent(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8").lower()
        abstract = (ROOT / "paper/main.tex").read_text(encoding="utf-8").lower()
        self.assertIn("does not prove the riemann hypothesis", readme)
        self.assertIn("does not prove the riemann hypothesis", abstract)
        self.assertIn("does not determine the parity", readme)
        self.assertIn("no cross-parameter spectral convergence", abstract)

    def test_growth_quantifiers_and_strip_factor(self) -> None:
        intro = (ROOT / "paper/sections/01_introduction.tex").read_text(
            encoding="utf-8"
        )
        growth = (ROOT / "paper/sections/05_growth_criteria.tex").read_text(
            encoding="utf-8"
        )
        self.assertIn(r"\frac{\kappa}{2}", intro)
        self.assertIn(r"\forall", growth)
        self.assertIn(r"\varepsilon>0", growth)
        self.assertIn(r"\frac12c_{\rho_0}", growth)
        self.assertRegex(growth, re.compile(r"No\s+rightmost-zero"))

    def test_distinct_zero_and_multiplicity_convention(self) -> None:
        paper = "\n".join(
            path.read_text(encoding="utf-8")
            for path in sorted((ROOT / "paper").rglob("*.tex"))
        )
        self.assertIn(r"\sum_{\rho}^{\mathrm{dist}}m_\rho", paper)
        self.assertNotRegex(
            paper,
            re.compile(r"sum over the multiset", re.IGNORECASE),
        )

    def test_pole_moment_collision_is_removed_from_paper(self) -> None:
        sections = "\n".join(
            path.read_text(encoding="utf-8")
            for path in sorted((ROOT / "paper/sections").glob("*.tex"))
        )
        self.assertIn(r"P_h=\widehat h(i/2)", sections)
        self.assertNotIn(r"M_h=\widehat h(i/2)", sections)

    def test_github_markdown_uses_supported_math_delimiters(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn(r"\[", readme)
        self.assertNotIn(r"\]", readme)


if __name__ == "__main__":
    unittest.main()
