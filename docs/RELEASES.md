# Release procedure

1. Review the candidate's source, license, and asset provenance.
2. Complete its README and document an installation/rollback test on a clean supported game build.
3. Stage only reviewed distributable files separately from the development directory.
4. Run the packaging tool from the repository root:
   `python tools/package.py path/to/reviewed-staging-folder mod-name 1.0.0`
5. Inspect the ZIP and SHA-256 file in dist/. Create a GitHub Release tagged mod-name-v1.0.0, attach both files, and include compatibility, changes, prerequisites and known issues.
6. Update the mod catalog to link the release. Keep older compatible releases available.

The packaging tool does not verify licenses, scan malware, or test gameplay. Manual review is required.
