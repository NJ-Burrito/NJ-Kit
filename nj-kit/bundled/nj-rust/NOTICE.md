# Notice: rust-anything

This folder is a copy of [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) at commit 5d5d3fe (release v5.1.1), `plugin/skills/rust-anything`, MIT OR Apache-2.0, used under MIT. The licence text is in `LICENSE-rust-anything`. Local changes: the skill name `nj-rust`, a shorter `description` the note at the top of `SKILL.md`, and one long number in `languages/swift.md` written in words. The rest is the author's, unchanged.

Left out: the CLI itself (install it from the author's release or crates.io), the demos, the MCP config and the plugin files.

Scan before import: `skillspector scan --no-llm` on exactly these files gave LOW, 10/100. Both findings are the unpinned `npx jest` in an example; the folder holds no executable file.
