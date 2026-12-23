"""Single source of truth for the app version."""
VERSION = "4.60.1"
# Shown by the in-app "What's new" dialog. Lives HERE so it ships inside the
# exe and works offline / while GitHub is unreachable — the dialog used to
# show only "See the release page for details." whenever the release fetch
# failed. Update together with VERSION on every release.
HIGHLIGHTS = """\
• Choose the minimum rare item tier in Magic & Rare. The default stays at tier 4. Lower it to check more drops without changing the score. Jewels and Fracture rules are unchanged.

• The item checker now shows your chosen tier and score, including per-slot settings.

• Disabled slots show as off. Copy enabled rules skips them and respects the main switch. Generate a new pickit to apply changes.

Also in 4.60.0:

• Added 18 endgame bases across one-handed swords, two-handed swords, daggers, traps, talismans and bucklers in Magic & Rare, Fracture, Exceptional and Craft Bases.

• Added rare and fracture rules for shields. Expanded crafting choices for maces, sceptres, shields, belts and quivers.

• Updated rare scoring and fracture rules using current PoE 2 item stats, including caster skill levels, glove critical chance and quiver damage.

• The default rare equipment rule still requires item tier 4 or higher. Map tier is separate. Three new spell damage stats are left out because the bot's supported list does not include them. Generate a new pickit after updating. Existing files keep their old rules.
"""
