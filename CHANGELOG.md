# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

### Planned

- Incorporate new sketches

### Added

- Added new folder sketches/battery/, with
  "Is the battery worth it?"

---

## [0.1.0] - 2026-12-20

### Added

- Native PyPSA inspection and independent HiGHS dispatch runs on Python 3.14.
- Synthetic battery investment comparisons at two gas costs.
- JSON evidence, native networks, linear problems, and reproducibility tests.

---

## Notes on versioning and releases

We use **SemVer**:

- **MAJOR** - Breaking changes.
- **MINOR** - Backward-compatible additions.
- **PATCH** - Fixes, documentation, and tooling.

Package versions are derived from Git tags. Tag `vX.Y.Z` to release.

## Release Procedure (Required)

Follow these steps exactly when creating a new release.

### Task 1. Update release metadata (manual edits)

IMPORTANT: `pyproject.toml`:
Update if deps `highspy` or `pypsa` versions change.

1.1. CHANGELOG.md: add section, move unreleased entries, update links
1.2. `CITATION.cff` - update `version` and `date-released`
1.3. `pyproject.toml` - update build system `fallback-version`

Do not manually edit the generated `src/se_adapter_pypsa/_version.py`.

### Task 2. Set Up & Validate

Recommended on Windows. Keep tools updated and check Markdown (requires extra tooling).

```shell
git update-git-for-windows
uv self update
uvx pup-clean@latest
uvx pup-clean@latest --delete
npx markdownlint-cli2 --fix

# check complexity; no output is good C or below is good
uvx radon cc src -s -a -n C
uvx radon cc src -s -a
uvx radon mi src -s
```

Required. Update GitHub Actions and
pin all action references to specific vx.y.z SHAs.
Then audit the resulting GitHub configuration
for security findings.
Informational/ignored and some suppressed are fine.

```shell
uvx gha-tools@latest autoupdate --pin=all -s specific --write .github/workflows
uvx zizmor@latest .github/
```

Always last. Get situated for release.
If Mac/linux, use `bash sit.sh`.

```shell
./sit.ps1
uvx cffconvert --validate
uvx --with packaging validate-pyproject pyproject.toml
uvx se-manifest-schema validate-manifest --strict
```

```shell
# Verify the adapter in a fresh output directory.
uv run se-adapter-pypsa release-check

# Remove old build artifacts.
Remove-Item -Recurse -Force dist -ErrorAction SilentlyContinue

# Build both distributions.
uv build

# Validate only Python distribution artifacts.
$artifacts = Get-ChildItem dist -File |
    Where-Object { $_.Name -match '\.(whl|tar\.gz)$' } |
    Select-Object -ExpandProperty FullName

uvx twine check @artifacts

# Verify that the wheel contains the adapter and entry point.
uv run python -c "from pathlib import Path; from zipfile import ZipFile; z = ZipFile(next(Path('dist').glob('*.whl'))); assert 'se_adapter_pypsa/adapter.py' in z.namelist(); assert any(b'se_adapter_pypsa:main' in z.read(n) for n in z.namelist() if n.endswith('.dist-info/entry_points.txt'))"
```

### Task 3. Commit, push, tag

```shell
git add -A
git commit -m "Prepare X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success:

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

## Only As Needed (delete a tag)

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/structural-explainability/se-adapter-pypsa/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/structural-explainability/se-adapter-pypsa/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
