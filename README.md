# Alex’s Med-Onc Handbook

Cursor project under **Projects → GU-clinic** for living oncology clinic notes.

GU pathways live here; lung/heme/etc. can be added under `pathways/` later without a new project.

## Open the wiki

Personal handbook website (owner-private): <https://alex-med-onc-handbook.airyshell9.chatgpt.site>

Existing GitHub Pages edition: <https://alexanderb95-jpg.github.io/OncologyWiki/>

See [Handbook workflow](docs/HANDBOOK.md) for citation standards, review notes and updating the private website.

For a local static view (`file://`):

```bash
open site/index.html
```

No local port server is required.

After edits: `python3 scripts/build_wiki.py`

## Layout

```
pathways/gu/{disease}/{setting}/
  evidence.md
  dotphrase.md

# Later examples (same project):
# pathways/lung/nsclc/...
# pathways/heme/aml/...

inbox/
site/          # generated HTML — do not hand-edit
scripts/
```

Open this folder: `/Users/Alex/Projects/GU-clinic`  
(`~/Documents/GU-clinic` is a symlink to the same tree.)

Sister product (biomarker / methylation): `/Users/Alex/Documents/EpiAI`.

## Updating

- Edit markdown; bump **Last reviewed**, **Next review**, **Changelog**.
- `save to knowledge base` in clinical chats writes here (opt-in).
- Inbox: `python3 scripts/inbox_refresh.py` → review → promote → rebuild.

### Interactive Epic phrase controls

For a fill-in constrained by published trial eligibility or a risk tool, use an
annotated control in `dotphrase.md` rather than `***`:

```md
{{select:control-id|Visible label|Option one|Option two}}
{{calc:keynote-564|KEYNOTE-564 eligibility}}
```

The rendered control updates both the displayed phrase and the Copy payload.
`select` is for a bounded, source-defined choice. `calc` is for a calculator
implemented in `scripts/build_wiki.py`; its definition belongs on the paired
evidence page. See `.cursor/rules/dot-phrases.mdc` for the authoring rules.

## Not

- OneNote / Notion / Canvas
- Separate MedOnc-wiki project (that folder is a pointer back here)
- PHI / patient chart
