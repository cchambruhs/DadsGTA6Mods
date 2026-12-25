# Release procedure

1. Review the candidate's source, license, and asset provenance.
2. Complete its README with original creator credits, official source, upstream version, license and documented Dad's Improvements (original behavior → specific change → benefit → verification). Include required notices and document an installation/rollback test on a clean supported game build. Hold any release with unresolved attribution or redistribution permission.
3. Stage only reviewed distributable files separately from the development directory.
4. Run the packaging tool from the repository root:
   `python tools/package.py path/to/reviewed-staging-folder mod-name 1.0.0`
5. Inspect the ZIP and SHA-256 file in dist/. Create a GitHub Release tagged mod-name-v1.0.0, attach both files, and include compatibility, the original creator(s) and official source, Dad's improvement breakdown, prerequisites and known issues. Ensure the ZIP includes the README and required credits and notices.
6. Update the mod catalog to link the release, original source and improvement breakdown. Keep older compatible releases available.

The packaging tool does not verify licenses, scan malware, or test gameplay. Manual review is required.
