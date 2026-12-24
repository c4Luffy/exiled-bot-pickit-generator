"""Single source of truth for the app version."""
VERSION = "4.60.2"
# Shown by the in-app "What's new" dialog. Lives HERE so it ships inside the
# exe and works offline / while GitHub is unreachable — the dialog used to
# show only "See the release page for details." whenever the release fetch
# failed. Update together with VERSION on every release.
HIGHLIGHTS = """\
• Item Check no longer counts rare gear as a match for normal-only Craft or Chance rules. It checks Exceptional quality, socket count and item level, and respects disabled Waystones.

• Fracture previews use the selected gear type. Item Check now considers eligible Magic and Rare bases even when they are not already fractured. Two-handed mace examples appear under the right category.

• New profiles remember the minimum rare tier, scoring settings, gear switches and flask settings. Older profiles keep your current choices for missing settings.

• Item Check warns when pickup settings have changed since generation. Generate once with this version to start tracking changes.

• Renamed Currency only to Currency focus. Craft, Chance, Fracture and flask switches still work independently. Save your profile again to include the new settings.

Also in 4.60.1:

• Choose the minimum rare item tier in Magic & Rare. The default stays at tier 4. Lower it to check more drops without changing the score. Jewels and Fracture rules are unchanged.

• The item checker now shows your chosen tier and score, including per-slot settings.

• Disabled slots show as off. Copy enabled rules skips them and respects the main switch. Generate a new pickit to apply changes.
"""
