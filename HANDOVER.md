# HANDOVER

KindPath Collective public website. Updated 23 December 2026.

## What the site says now

- KindPath is not operating yet and is not taking referrals.
- Incorporated association (INC2600382). ACNC application under assessment. Not a registered charity, no tax-deductible donations, not a registered NDIS provider.
- Two planned activities: NDIS and allied service advocacy, and social advocacy. Adults in the Northern Rivers, by referral from another service.
- Research on service fragmentation, at the planning stage. No recruitment, no findings.
- The founders' sole-trader support work is separate from KindPath.

This matches KindPath's 16 December 2026 reply to the ACNC. If the direction changes, tell the ACNC first, then change the site.

## Do not publish

- "Free advocacy service", Specialist Support Coordination, KindPath Succession or consultancy as KindPath services.
- "Charity", "NDIS registered", or anything suggesting KindPath delivers supports.
- Any real participant's situation, even without a name.

## Where to edit

- `STATUS` in `build.py` is the single status statement for Home, About and the plans page.
- `UPDATED` in `build.py` is the date shown in the footer.
- Policies are in `content/policies/*.md`. Do not hand-edit generated HTML.

## Logo

The header uses `assets/kindpath-logo-name.png`: the original logo with the "Advocacy & NDIS supports" line removed, because KindPath doesn't deliver NDIS supports. The original file is unchanged.

## Build

```bash
pip install -r requirements.txt
python build.py
python -m http.server 8090
```

GitHub Pages deploys from `main`. Do not merge until Sam has read the change.
