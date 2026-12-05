# CodeFile

<img src="assets/codefile-logo.svg" alt="CodeFile logo" width="96" align="right">

A native Android viewer for source code and text. Open a file or share text from another app, then read it with syntax colors, line numbers, search, diffs, themes, Markdown and JSON previews, and PDF export. Everything runs on the device; the only network use is optional AI analysis of a snippet you preview and send yourself.

`com.TechHurts.CodeFile` · `v26.1205.003` · Android 7.0+ (minSdk 24, targets API 36)

CodeFile uses native Android Views and the Sora `CodeEditor` widget. There is **no WebView, browser UI, JavaScript runtime, HTML, or CSS** in the app. TextMate JSON files are grammar data interpreted by a Java highlighting engine.

## Screenshots

<p>
  <img src="screenshots/01-code-view.png" alt="Syntax-highlighted Java with line numbers" width="23%">
  <img src="screenshots/02-search-ribbon.png" alt="Search ribbon" width="23%">
  <img src="screenshots/03-view-ribbon.png" alt="View ribbon with wrap, zoom and fit width" width="23%">
  <img src="screenshots/04-navigation-ribbon.png" alt="Navigation ribbon" width="23%">
</p>
<p>
  <img src="screenshots/05-markdown-preview.png" alt="Native Markdown preview" width="23%">
  <img src="screenshots/06-json-tree.png" alt="Expandable JSON tree" width="23%">
  <img src="screenshots/07-github-file-copy.png" alt="A GitHub file opened from its link, with Share file and Save copy" width="23%">
  <img src="screenshots/08-yaml-tree.png" alt="YAML as an expandable tree" width="23%">
  <img src="screenshots/09-patch-view.png" alt="A patch file with line numbers and colored changes" width="23%">
  <img src="screenshots/10-pdf-paper-size.png" alt="Choosing a paper size for Share PDF" width="23%">
</p>

Code view with the Office-style ribbon · Search · View · Navigation · Markdown preview · JSON tree · a GitHub file with Share file and Save copy · YAML tree · patch view · PDF paper size.

### Regenerating the screenshots

Screenshots are captured on an emulator with [android_screen_runner](https://github.com/maxfridbe/android_screen_runner), driven by [`scripts/screenshots.ts`](scripts/screenshots.ts). With a debug APK in `output/codefile/` and the runner's emulator started:

```sh
RUNNER_SCRIPTS=<runner>/scripts/emulator.sh <runner>/artifacts/android-screen-runner run scripts/screenshots.ts
```

Images land in `screenshots/`.

## Supported features

**Opening content**
- System file picker, multiple open files (up to 20 tabs, 8 MiB each), UTF-8 and BOM-marked UTF-16
- **Clipboard** button: open copied text with no file name; **Paste** dialog (file name optional)
- Android VIEW, EDIT, SEND, SEND_MULTIPLE and PROCESS_TEXT intents; shared text becomes a document
- **GitHub links** (`github.com/…/blob/…`, `…/raw/…`, `raw.githubusercontent.com`) opened from a browser, another app or a shared URL; public files only

**Reading**
- Syntax highlighting for 68 language definitions (78 TextMate grammars) with 14 paired light/dark themes
- Line numbers, wrapping, fit width, pinch zoom (8–40 sp), whitespace markers, bracket matching, block guides, current-line highlight
- JetBrains Mono and Fira Code Nerd Fonts, adjustable size and spacing
- Phone, tablet, split-screen and foldable layouts with an Office-style collapsing ribbon

**Language detection**
- By file name or extension, by content when there is no usable name (`LanguageSniffer`: markers first, then a family tree of data, markup, C-like, indentation, shell/scripting, query and build languages)
- Always changeable: Navigation → Language, plus Auto-detect from content

**Search and navigation**
- Inline search with live match highlighting, match counts, case and regex options, go to line
- Symbols, Definition, References and Info (embedded JavaParser for Java, a local lexical index for other languages)

**Formatting**
- Brace-language reindent, JSON, JSON Lines, YAML (comments and anchors kept), XML, CSV/TSV, with source-line references in formatted previews

**Previews and viewers** (the contextual ribbon tab is named for the open format)
- **Markdown** rendered natively (headings, lists, quotes, code, tables, task lists, strikethrough)
- **Tree view** for **JSON**, **JSON with comments**, **JSON Lines**, **YAML**, **TOML**, **INI**, **.properties / .env** and **XML**
- **Diff** view for `.diff` / `.patch` files: line numbers, add/remove coloring, per-file counts
- **Table** view for CSV, TSV and semicolon/pipe-delimited text
- Visual **comparison** of any two open documents, unified or side by side, with patch export

**Selecting and annotating**
- Drag line numbers to select whole lines, standard text selection, colored highlights that follow wrapping and zoom

**Sharing and export**
- **Share** (preview, then optionally Ask an LLM), **Share file** (attachment, not text), **Share PDF**
- **PDF** keeps syntax colors, highlights, font, line numbers and source references, in your choice of **A4, Letter, Legal, A5, A6, B5, Executive or Tabloid**
- **Save** (UTF-8 copy), **Save copy** for remote files, **Copy**, share a compressed diagnostic log
- **Cast this** opens Android's Cast screen to mirror the viewer to a TV or display

**Optional AI analysis**
- Any OpenAI-compatible chat completions endpoint: OpenRouter, Ollama, LM Studio, your own server; only the snippet you preview is sent; keys are encrypted with Android Keystore

**Privacy**
- No ads, analytics or tracking SDKs; no account; documents stay on the device unless you share them or open a GitHub link

## Feature details

- Responsive phone, tablet, split-screen and foldable layouts. The ribbon spans the top of normal phone/tablet windows; separating vertical and horizontal hinges place the reader in an uninterrupted pane. Folding posture comes from Jetpack WindowManager. Wrap shows an accent fill and border while enabled, with an accessible On/Off state; Fit width adjusts text size within 8–40sp without changing Wrap. Native pinch zoom (8–40sp), zoom buttons, inertial scrolling, horizontal panning when wrapping is off, and fit-width reflow preserve document text.
- Office-style File / Search / View / Code / Navigation / Support ribbon with rounded tabs with accent top/side outlines and open bottom edges joined to the ribbon upper border; the surrounding top bar stays unframed, 112dp command groups, outlined primary tiles, two stacked secondary actions, separators and aligned group captions. Tabs and command groups scroll horizontally when they exceed the available width. Reading scroll collapses the ribbon; scrolling back expands it unless it was manually collapsed. Manual collapse stays locked until tapping a tab or Expand ribbon, then automatic scroll behavior resumes. Resting folds put the entire controls pane below a horizontal hinge and the code above it. CodeFile’s 40dp icon sits left of File; Settings is in Support and also opens when pressing the app icon. The filename row stays visible. Tapping the selected tab collapses the expanded ribbon; finger displacement controls its animation, avoiding feedback from editor layout changes.
- **GitHub links.** Open a `github.com/<owner>/<repo>/blob/<ref>/<path>`, `…/raw/…` or `raw.githubusercontent.com` link, from a browser, the GitHub app, another app's VIEW intent, or by sharing the URL to CodeFile, and the public file is fetched and shown with its own tab. A remote file adds **Save copy** (File → File copy) to write it to local storage. Only public files are supported: HTTPS only, no credentials, redirects refused, 8 MiB limit, nothing is fetched unless you open a link. Branch names containing `/` are ambiguous in `blob` links; use a commit SHA or a `raw` link for those.
- **Open from clipboard + language sniffing.** File → Files → **Clipboard** opens whatever text you copied, with no file name needed. `LanguageSniffer` guesses the language in two stages: unambiguous markers first (shebang, valid JSON/JSONL/JSONC, XML/HTML prologs, diff headers, Dockerfile, CSV/TSV), then a family tree in which structure (data, markup, C-like, indentation, shell/scripting, query, build) narrows the field and language signatures pick the leaf. The tab is named for the result (`clipboard.py`) and a toast says what it found. It is only a starting point: **Navigation → Language** still lists every language, plus **Auto-detect from content** to re-run the guess. Paste (type a name or leave it blank to sniff) and untitled shared text use the same guess.
- **Share file.** File → File copy → Share file sends the document you are viewing as an attachment (a read-only content URI to a private cache copy) rather than as pasted text; Share keeps the snippet preview and Ask-an-LLM flow.
- Read-only, selectable code with native scrolling, line numbers, wrapping, bracket matching, block guides, current-line highlighting, adjustable font/spacing, and whitespace display. Whitespace dots use a dedicated neutral gray, separate from syntax and accent colors, with light/dark theme variants.
- 68 bundled language definitions / 78 TextMate grammars, including Java, Kotlin, JS/TS/JSX/TSX, Python, C/C++, C#, Rust, Go, Swift, PHP, HTML/XML, CSS, SQL, shell, Markdown, JSON/YAML/TOML and more. Manual language selection; unknown formats use plain text.
- System document picker, multiple open files, paste, VIEW/EDIT, SEND/SEND_MULTIPLE, and PROCESS_TEXT intents. Incoming text from EXTRA_TEXT, PROCESS_TEXT, or ClipData can be saved through File → Save; EXTRA_TITLE supplies the suggested filename. Original documents are never overwritten. Save creates a UTF-8 copy.
- Native source-reference gutter for formatted previews. `~` labels are approximate. Built-in Java routines reindent brace-based languages while preserving existing lines, strings and comments; JSON formatting changes only whitespace.  This is not Prettier and does not rewrite quotes or semicolons. Python and other unsupported local formats retain their meaningful whitespace.
- Native YAML node formatting retains comments, scalar styles, aliases, custom tags and multiple documents. Inline-commented flow collections retain flow style. CSV/TSV formatting preserves field values; the Navigation → Table action supports comma, tab, semicolon and pipe delimiters with quoted/multiline fields. Table parsing is off the UI thread. XML pretty printing preserves mixed content and rejects DTDs/external entities. JSON Lines compaction preserves numeric tokens. TXT/log/INI/properties/TOML/Markdown keep meaningful whitespace and normalize line endings only.
- Native unified / side-by-side diff lists, line numbers, changed-text highlights, collapsed unchanged regions, previous/next change, patch export, sharing, and analysis. Both panes share row positions and vertical scrolling; long lines wrap.
- Native settings, inline search, line navigation, standard Copy selection toolbar, selection-based snippet ranges, Markdown fencing, clipboard, share chooser, and AI responses. All app action buttons use embedded Nerd Font glyphs.
- Inline search in its own Search ribbon with live native match highlighting, match counts, next/previous, case matching, regex validation, and ordinary match highlighting without redundant search actions. A single color swatch opens the native popup; Apply highlight stores current matches as document annotations that remain when the query changes or clears. Color presets are removed. Clear search is a labeled button that removes the query and its match selection while preserving manually highlighted text. The search panel follows the ribbon background.
- Tabbed Settings pages with compact value rows and a font preview with immediate theme application; changing a theme keeps the same editor and document. Fourteen light/dark palettes plus system matching: Carbon, Midnight, Dracula, Forest, Paper, High contrast, Nord dark/light, Catppuccin Mocha/Latte, Solarized dark/light, and Rosé Pine/Dawn. Theme accents color ribbon borders and code guides. Embedded JetBrains Mono and Fira Code Nerd Fonts. User-supplied adaptive logo, legacy fallback, and monochrome themed icon.
- Document/language/navigation status is consolidated into the horizontally scrollable bottom status bar. The filename remains above the editor.
- Support ribbon includes Log .gz, service details, licenses and diagnostics. Native gzip diagnostic-log sharing with `ACTION_SEND`, `application/gzip`, a read-only content provider, and temporary URI permission. Reports omit source, prompts, responses, endpoint URLs, and credentials.

## Previews

Markdown files expose an **MD** ribbon with **Preview**. Markwon renders headings, emphasis, lists, quotes, links, fenced code, GFM tables, strikethrough and task lists into native Android text spans. Preview follows the theme and uses the selected code font for code blocks. Remote images, embedded HTML and math rendering are not enabled. Preview supports up to 1 MiB of source.

JSON files expose a **JSON** ribbon with **View JSON tree**. Objects and arrays expand/collapse in a native recycled list. Rows show keys, types and values; tapping a scalar opens its full value and JSON path with Copy/Share. Parsing preserves numeric spellings and object entry order, accepts scalar roots and rejects malformed/trailing input. Limits are 2 MiB, 50,000 values and 128 nesting levels. Both previews parse off the UI thread and leave source text unchanged; format tabs follow file switches and language detection.

The same ribbon tab adapts to the open file and is named for it: **YAML**, **TOML**, **INI**, **Props** or **XML** offer **View tree** (the recycled native tree used for JSON; tapping a scalar shows its full value and path); **JSON** also covers `.jsonc` (comments and trailing commas are stripped before parsing), `.jsonl` / `.ndjson` (one node per record), `.geojson` and `.ipynb`; **Diff** offers **View diff** for `.diff` and `.patch` files. YAML trees refuse alias expansion bombs, TOML supports tables, arrays of tables, dotted keys, inline tables and multi-line strings and arrays, `.properties` dotted keys nest where unambiguous, and XML never resolves DTDs or external entities. Tree views share the 2 MiB, 50,000-value and 128-level limits; patch view supports 1 MiB / 20,000 lines.

## Navigation and LSP

The Navigation ribbon exposes Symbols, Definition, References, Info and Table directly. Go to line is in Search. Symbol results include inline filtering, kind/details, line/column and nearby source preview; tapping a result closes the popup and highlights its destination line. Service info is only in Support. Navigation starts automatically for each document; there is no language-server setup in Settings. Java uses an embedded JavaParser AST and symbol resolver for same-file declarations, references, symbols and hover. Other languages use a local lexical index. This does not provide project-wide semantic resolution or a full compiler for every language. Documents stay on the device during navigation.

Press a visible line number and slowly drag to select complete lines in either direction; dragging near the edge scrolls the document. Releasing opens a selection ribbon with Share, Copy, Export and Ask LLM. The analysis dialog previews the selected snippet before sending it.

Both the standard text-selection toolbar and the line-selection ribbon offer a colored highlight swatch. Tap it for a native popup containing Android RGB sliders, a hex field, Apply highlight and Clear colors. Highlight annotations follow exact selected ranges across wrapping, panning and zoom; overlapping colors replace only the overlapping range. Clear colors is also directly available when the selection intersects a highlighted range. They remain with each open document during the session and do not alter exported source. Original and formatted previews keep separate annotations; regenerating a changed preview clears its old annotations. Source references are drawn inside the native line-number gutter, so panning does not resize the editor. Both columns pan with unwrapped text and return at the left edge. Horizontal drags starting over numbers hand off to panning; slow vertical drags still select lines. Horizontal gestures cannot collapse the ribbon, and horizontal edge stretch is cleared to allow immediate reversal.

File’s Sharing group and the selection ribbon include **Share PDF**, which first asks for a paper size (A4, Letter, Legal, A5, A6, B5, Executive or Tabloid; the choice is remembered). PDF export uses Android’s native PDF canvas and preserves exact selected text, syntax colors and emphasis, theme background, font, line spacing, tab stops, applied highlights, the line-number setting, and original-source references in formatted previews. It reflows to the chosen paper width with a 10pt font and pagination; cursor/selection handles, editor guides, and temporary search matches are interactive UI and are omitted. With no text selected it exports the full displayed document. A read-only content URI is shared through Android’s chooser. PDF export supports up to 1 MiB of text and 500 pages.

## OpenRouter and local APIs

Settings accepts any compatible full chat completions endpoint and model ID. OpenRouter, Ollama, and LM Studio presets are included. Examples:

- `https://openrouter.ai/api/v1/chat/completions`
- `http://127.0.0.1:11434/v1/chat/completions`
- `http://192.168.1.20:1234/v1/chat/completions`

Localhost means this Android device. For a computer use its private LAN IP. Local HTTP is accepted for localhost and private/loopback/link-local IP addresses; public endpoints require HTTPS. Redirects are refused. API keys are optional for local servers, encrypted with Android Keystore, and stored separately for each exact endpoint URL. Existing endpoint keys from earlier builds remain usable. Viewer settings now use native SharedPreferences.

Only the previewed snippet is sent when **Send preview to API** or the selection dialog’s **Ask LLM** is tapped. Responses are native selectable text. Select a model actually available on your endpoint; presets are examples.

## Build

Requires Python 3 and Docker/Podman. No Node/npm or browser tooling is required. AndroidBase supplies JDK 17, Gradle 8.11.1, SDK 36 and build-tools 35.0.0. Native library versions are pinned in `apps/codefile/app/build.gradle.kts`.

```sh
./build.sh codefile
# Reuse an existing AndroidBase image:
SKIP_IMAGE_BUILD=1 BUILD_TASK='assembleDebug assembleRelease lint testDebugUnitTest checkNativeStyle' ./build.sh codefile
./scripts/test-java.sh
python3 scripts/audit-native-apk.py output/codefile/codefile-$(cat VERSION)-release.apk
```

APKs: `output/codefile/`. Signing uses the existing private `keystore/`, excluded from source control. Back it up for future updates. CI builds/tests and uploads artifacts. Pushing a `v*` tag, or running the workflow by hand, also publishes a GitHub Release with the APK, AAB and checksums (see below).

### Releases

Pushing a tag that equals `VERSION` publishes a GitHub Release carrying the release APK, the AAB and SHA-256 checksums:

```sh
git tag "$(cat VERSION)" && git push origin "$(cat VERSION)"
```

The workflow refuses a tag that differs from `VERSION`. To publish APKs signed with your own key, add repository secrets `ANDROID_KEYSTORE_B64` (`base64 -w0 keystore/release.keystore`) and `ANDROID_KEYSTORE_PROPERTIES` (the contents of `keystore/keystore.properties`). Trusted branch builds and tagged releases fail if either secret is missing. Pull requests without secrets may use an ephemeral key for checks, but do not publish releases.

`VERSION` uses `vYY.MMDD.###`; increment the suffix for another release that day. Android versionCode is days since 2000-01-01 × 1000 + suffix. `VERSION_NAME` can override it. Native preparation rejects any browser-runtime asset accidentally added to the APK.

## Verification and limits

Native Robolectric tests cover the Android activity and read-only editor, absence of browser Views, incoming text intents, native settings, gzip reports, touch pinch zoom, visible word wrapping, and simulated tablet/hinge layouts. Release auditing rejects WebView DEX references and browser runtime assets. Pure Java tests exercise source references, formatting, snippet fences, symbol lookup, diff patches, and API endpoint rules. A physical device is needed to verify installed document/share providers and your live API servers.

Limits: 8 MiB text per file; 20 tabs; 1 MiB for formatting/navigation; 1 MiB / 20,000 combined lines per diff; 180,000 characters per text snippet and 120,000 per analysis. UTF-8 and BOM-marked UTF-16 are accepted. Documents remain in memory and are not restored after process death. Long-running requests have timeouts.

## Open source

Bundled notices and font licenses are available in Settings. Sora is unmodified LGPL-2.1-or-later; its corresponding source is included in `third-party/source/sora-editor-0.23.4.tar.gz`. To relink a modified editor, build the source modules as AARs, replace the two Sora dependencies in the app's Gradle file with local AAR dependencies (retaining their transitive dependencies), and rebuild using this source workspace. Reverse engineering for debugging modifications of the LGPL component is permitted.

Grammar provenance: VS Code 1.95.3 extensions (MIT and upstream notices), plus Kotlin/Lua grammars from Sora's sample. Sources and licenses are listed in `apps/codefile/app/src/main/assets/NOTICES.txt`. The original supplied SVG remains in `assets/codefile-logo.svg`.

## Code quality

Native Java source is formatted with google-java-format 1.22.0. `checkNativeStyle` enforces maximum nesting for `if`, `for`, and `try` blocks in CI. Ribbon layout, fold layout, table rendering and data formatting live in separate classes; formatting and table background work use named methods to avoid nested callback chains. The installed `android-dev` skill includes a Java-specific reference used during this review.

YAML dependency: SnakeYAML Engine 2.9, Apache-2.0. The app composes data nodes and emits them without constructing arbitrary Java objects. Its license is bundled with Settings → About & diagnostics → Open-source licenses.

Ribbon design references: [Microsoft command sizing and group collapse](https://learn.microsoft.com/en-us/office/dev/add-ins/design/add-in-commands) and the classic Word ribbon's large-primary/stacked-secondary hierarchy. Implemented with native Android Views; no desktop or browser control is embedded.

## Startup and store handoff

The active syntax theme loads on demand, font assets are cached per process, incoming shares skip the welcome document, diagnostic writes run off the main thread, and syntax startup updates the existing editor without resetting its content/selection. Navigation initializes once the language is known. Support logs include first-frame and syntax-ready timings. Use `scripts/benchmark-startup.sh` on a device for before/after cold-start measurements; no device speedup percentage is claimed.

The isolated `codefile-builder` targets API 36 and generates signed APK/AAB artifacts plus R8 mappings. Run `SKIP_IMAGE_BUILD=1 scripts/release-store.sh` after building that image; the script requires the existing signing key. See [store handoff](store/RELEASE.md), [listing copy](store/listing.md), [privacy policy](store/privacy-policy.txt), and [Data safety worksheet](store/data-safety.md). A public policy URL, owner contact/Console declarations and installed-release device validation remain owner/device gates before publishing.
