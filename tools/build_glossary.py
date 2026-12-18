"""Builds the EN -> RU UI glossary for the AI skill from the app's .resw string tables.

Usage: python tools/build_glossary.py <path-to-Strings-folder>
       (the folder that contains en-US/Resources.resw and ru-RU/Resources.resw)

Writes skills/wallactive/references/ui-glossary.md.

Only short UI labels are kept (buttons, menu items, headers, options). When one English
label maps to several Russian ones, the script lists every pair with its context; CONTEXT
below holds the hand-written notes that tell the variants apart.
"""
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "skills" / "wallactive" / "references" / "ui-glossary.md"

# Keys whose prefix marks a UI label worth listing. Long help texts are skipped by length.
MAX_LEN = 60

# Keys that exist in the .resw but are not used anywhere in the app's code (checked by hand).
UNUSED = {
    "BuilderParamInteractive", "BuilderBackgroundGradient", "BuilderApply",
    "BuilderNamePrompt", "BuilderAddedMessage",
}

# Keys of features hidden in Store builds (developer builds only).
HIDDEN = {"ShowInExplorer", "ExportWallpaperMenuItem", "BuilderSaveZip", "LoginGoogleButton"}

# Hand-written context for English labels that have several Russian translations.
CONTEXT = {
    "PlayNowTooltip": "card button / context menu: makes the wallpaper active now",
    "PlaylistPlayButton": "playlist header: starts the playlist",
    "AddWallpaperButton": "nav rail: opens the Add wallpaper wizard",
    "PlaylistAddButton": "wallpaper card: puts it into the playlist",
    "SettingsAudioHeader": "Settings page section",
    "MonitorSoundHeader": "Monitors page card",
    "BuilderMusicSound": "builder: volume of the added audio file",
    "DuplicateWallpaperMenuItem": "My Wallpapers context menu: independent local copy",
    "PlaylistSaveAsButton": "Playlists page: saves the draft as a playlist",
    "CatalogUpdateButton": "card: installs a newer version from the catalog",
    "UpdatesLabel": "Settings > About: app updates",
    "BuilderSettingOff": "wallpaper settings: effect switch",
    "BuilderEffectOff": "builder effect card status when hidden",
    "ThemeSettingsResetButton": "Wallpaper settings panel",
    "BuilderResetEffect": "builder effect card",
    "DeleteWallpaper": "My Wallpapers context menu",
    "BuilderRemoveEffect": "builder effect card",
    "BuilderClearFile": "builder image setting",
    "HotkeyClear": "Settings > Hotkeys",
    "PreviewCacheClear": "Settings > Storage",
    "CatalogInstalled": "catalog card status",
    "InstalledPageTitle": "My Wallpapers page title",
    "DuplicateBadge": "My Wallpapers card badge",
    "DuplicatePlaylistMenuItem": "playlist context menu: makes a copy",
    "PlaylistRemoveButton": "wallpaper card: takes it out of the playlist",
    "WizardRemoveTag": "Add wallpaper wizard: removes a hashtag",
    "LoginDialogTitleSignIn": "sign-in dialog title",
    "LoginPrimaryButtonSignIn": "sign-in dialog button",
    "AccountSignIn": "sign-in button",
    "AccountNavSignedOut": "title bar, when not signed in",
    "ThemeSystem": "Settings > Theme option",
    "LanguageSystem": "Settings > Language option",
    "CatalogPopularHeader": "catalog section header",
    "SortPopular": "sort option",
    "SortName": "sort option",
    "SortSize": "sort option",
    "ReportWallpaper": "catalog: report a wallpaper",
    "ReportResultTitle": "report result dialog title",
    "FilterTypeLocal": "My Wallpapers filter",
    "LocalBadge": "My Wallpapers card badge",
    "CatalogDetailsAdded": "catalog wallpaper details: date added",
    "BuilderEffectAdded": "Add effect dialog: effect already added",
    "WizardStepPreview": "Add wallpaper wizard step",
    "TutorialBuilderAddTitle": "builder: live preview area",
    "WizardPreviewTitle": "Add wallpaper wizard: preview area",
    "WizardFileSize": "wizard / details: file size",
    "BuilderParamSize": "builder effect setting",
    "AddWallpaperNameLabel": "Add wallpaper wizard field",
    "PrivacyPolicyLinkText":"RU text is in the instrumental case (taken from the sign-in sentence)",
    "TermsOfServiceLinkText": "RU text is in the instrumental case (taken from the sign-in sentence)",
}

# Groups by key prefix, in the order they are printed.
GROUPS = [
    ("Navigation and window", ("AppDisplayName", "AppTitle", "InstalledTabHeader", "InstalledPageTitle", "PlaylistsTabHeader",
                               "PlaylistsPageTitle", "CatalogTabHeader", "BuilderTabHeader", "MonitorSettingsTitle",
                               "PremiumNavLabel", "SettingsButton", "AddWallpaperButton", "AccountNav", "HidePanel")),
    ("Tray menu", ("Tray",)),
    ("My Wallpapers: cards, menu, filters", ("PlayNow", "CurrentlyShowing", "InRotation", "EnableRotation", "DisableRotation",
                                             "PlaylistAdd", "PlaylistRemove", "ShowDetails", "ShowInOnlineCatalog", "PublishToServer",
                                             "PublishUpdate", "EditWallpaper", "OpenInBuilder", "CreateVariant", "DuplicateWallpaper",
                                             "DeleteWallpaper", "DeleteConfirm", "LocalBadge", "AlreadyPublished", "PendingReview",
                                             "DuplicateBadge", "VariantBadge", "OriginalBadge", "Filter", "Sort", "InstalledSummary",
                                             "UpdatePending", "UpdateRejected", "Alignment", "ThemeSettings", "NowPlaying")),
    ("Playlists", ("Playlist", "AddPlaylist", "DuplicatePlaylist")),
    ("Online Catalog", ("Catalog", "Report", "AuthorSystem", "Variant", "NoVariants", "CopyWallpaperName")),
    ("Add wallpaper wizard", ("Wizard", "AddWallpaper", "AspectRatio")),
    ("Wallpaper builder", ("Builder",)),
    ("Monitors", ("Monitor",)),
    ("Settings", ("Settings", "Language", "Theme", "LaunchAtStartup", "Tutorial", "Weather", "WallpaperAudio", "Pause",
                  "Hotkey", "Preview", "About", "Updates", "PrivacyPolicy", "TermsOfService", "LowMemory", "WebView2")),
    ("Account and Premium", ("Login", "Profile", "Avatar", "Account", "Premium")),
]


def load(path: Path) -> dict:
    values = {}
    for data in ET.parse(path).getroot().iter("data"):
        value = data.find("value")
        if value is not None and value.text is not None:
            values[data.get("name")] = value.text.strip()
    return values


def group_of(key: str):
    for title, prefixes in GROUPS:
        if key.startswith(prefixes):
            return title
    return None


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    strings = Path(sys.argv[1])
    en = load(strings / "en-US" / "Resources.resw")
    ru = load(strings / "ru-RU" / "Resources.resw")

    rows = defaultdict(list)
    by_english = defaultdict(set)
    for key, text in en.items():
        if key in UNUSED or key in HIDDEN or key not in ru:
            continue
        if key.startswith("BuilderEffectDesc.") or len(text) > MAX_LEN or "\n" in text:
            continue
        title = group_of(key)
        if title is None:
            continue
        rows[title].append((key, text, ru[key]))
        by_english[text].add(ru[key])

    ambiguous = {e for e, variants in by_english.items() if len(variants) > 1}

    lines = [
        "# Wallactive UI glossary: English -> Russian",
        "",
        "Generated by `tools/build_glossary.py` from the app's string tables (en-US and ru-RU).",
        "Use it to name a button or menu item for a user whose Windows/app language is Russian.",
        "Labels marked **(!)** have several Russian translations - pick the one whose context matches.",
        "Effect names in the wallpaper builder (Rain, Matrix, Sakura, ...) and dropdown values inside",
        "effect settings are not translated: they appear in English in every language.",
        "",
    ]
    for title, _ in GROUPS:
        if not rows[title]:
            continue
        lines += [f"## {title}", "", "| English | Russian | Context |", "|---|---|---|"]
        seen = set()
        for key, text, russian in sorted(rows[title], key=lambda r: r[1].lower()):
            if (text, russian) in seen:
                continue
            seen.add((text, russian))
            mark = " **(!)**" if text in ambiguous else ""
            context = CONTEXT.get(key, "")
            lines.append(f"| {cell(text)}{mark} | {cell(russian)} | {cell(context)} |")
        lines.append("")

    if ambiguous:
        lines += ["## Labels with several Russian translations", ""]
        for text in sorted(ambiguous, key=str.lower):
            lines.append(f"- **{cell(text)}**: " + "; ".join(sorted(by_english[text])))
        lines.append("")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"{sum(len(v) for v in rows.values())} labels, {len(ambiguous)} ambiguous -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
