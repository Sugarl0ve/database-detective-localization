// Runtime half of the translation mod. Patch.cs makes the game's DLLs call these methods:
// T (strings in code), Ui (captions in scenes), Opts (drop-downs), Asset (text files), Spr (pictures), Fit and Set (caption size).
// AddLanguages, LanguageApply and ChangeLanguage (the list in the settings), Remember (static fields to fill again).
// The names RuLoc, T, Ui, ... are looked up by Patch.cs. Data: the language folder next to this DLL.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Runtime.CompilerServices;
using System.Text;
using TMPro;
using UnityEngine;
using UnityEngine.TextCore.LowLevel;
using UnityEngine.UI;

public static class RuLoc
{
    static readonly Dictionary<string, string> code = new Dictionary<string, string>();
    static readonly Dictionary<string, string> ui = new Dictionary<string, string>();
    static readonly Dictionary<string, string> fit = new Dictionary<string, string>();
    static string root;
    static bool ready;
    static string language;
    static readonly string Folder = Path.GetDirectoryName(typeof(RuLoc).Assembly.Location), LanguageFile = Path.Combine(Folder, "language.txt");

    static void Init()
    {
        if (ready) return;
        ready = true;
        try
        {
            if (language == null) language = File.Exists(LanguageFile) ? File.ReadAllText(LanguageFile).Trim() : "uk";
            int known = 0;
            while (known < Languages.GetLength(0) && Languages[known, 0] != language) known++;
            if (known == Languages.GetLength(0)) language = "uk";
            root = Path.Combine(Folder, language); // "en" has no folder: nothing is found and everything stays as it is in the game
            Load("code.tsv", code);
            Load("names.tsv", code);
            Load("ui.tsv", ui);
            Load("fit.tsv", fit);
            LoadLookalikes();
            var folder = Path.Combine(root, "images");
            if (Directory.Exists(folder))
                foreach (var file in Directory.GetFiles(folder, "*.png"))
                    images.Add(Path.GetFileNameWithoutExtension(file));
            Debug.Log("[RuLoc] " + Path.GetFileName(root) + " code=" + code.Count + " ui=" + ui.Count + " images=" + images.Count);
        }
        catch (Exception e) { Debug.Log("[RuLoc] init: " + e); }
    }

    static string[] Lines(string file)
    {
        var path = Path.Combine(root, file);
        return File.Exists(path) ? File.ReadAllLines(path, Encoding.UTF8) : new string[0];
    }

    static void Load(string file, Dictionary<string, string> table)
    {
        foreach (var line in Lines(file))
        {
            int tab = line.IndexOf('\t');
            if (tab > 0) table[Unescape(line.Substring(0, tab))] = Unescape(line.Substring(tab + 1));
        }
    }

    static string Unescape(string s)
    {
        if (s.IndexOf('\\') < 0) return s;
        var b = new StringBuilder();
        for (int i = 0; i < s.Length; i++)
        {
            if (s[i] != '\\' || i + 1 == s.Length) { b.Append(s[i]); continue; }
            i++;
            b.Append(s[i] == 'n' ? '\n' : s[i] == 't' ? '\t' : s[i]);
        }
        return b.ToString();
    }

    // ---- the language list in the settings window

    // Folder, name, what the player reads next to the list.
    static readonly string[,] Languages = {
        { "uk", "Українська", "Після зміни мови гра\nвийде в головне меню" },
        { "ru", "Русский", "После смены языка игра\nвыйдет в главное меню" },
        { "en", "English", "Changing the language returns\nyou to the main menu" } };
    static string chosen; // another language, not applied yet
    static Button apply;
    static readonly HashSet<RuntimeTypeHandle> remembering = new HashSet<RuntimeTypeHandle>();

    public static void Remember(RuntimeTypeHandle type) { remembering.Add(type); }

    // The end of Settings.Awake: the window grows and gets one more frame, made of copies of the "Display" one.
    public static void AddLanguages(Component settings, Button applyButton)
    {
        try
        {
            Init();
            chosen = null;
            apply = applyButton;
            const float Added = 82;
            var window = (RectTransform)settings.transform;
            var display = window.Find("Display");
            if (display == null) return;
            var tops = new List<float>();
            foreach (Transform child in window) tops.Add(window.rect.yMax - child.localPosition.y);
            float bottom = window.rect.height;
            window.sizeDelta += new Vector2(0, Added);
            window.anchoredPosition -= new Vector2(0, Added / 2);
            for (int i = 0; i < tops.Count; i++)
            {
                var child = window.GetChild(i);
                child.localPosition = new Vector3(child.localPosition.x, window.rect.yMax - tops[i], child.localPosition.z);
            }

            Copy(display, "Display Panel", window, 15, bottom + 8, window.rect.width - 30, 62);
            var title = Copy(display, "Display Title", window, 27, bottom - 4, 300, 22).GetComponent<TMP_Text>();
            title.text = "Мова / Язык / Language";
            title.textWrappingMode = TextWrappingModes.NoWrap;
            var note = Copy(display, "Display Title", window, 290, bottom + 20, 220, 40).GetComponent<TMP_Text>();
            note.fontSize = 16;

            var list = Copy(display, "Dropdown", window, 55, bottom + 16, 163, 35).GetComponent<TMP_Dropdown>();
            list.onValueChanged = new TMP_Dropdown.DropdownEvent(); // the copy would change the resolution
            var folders = new List<string>();
            var names = new List<string>();
            var notes = new List<string>();
            for (int i = 0; i < Languages.GetLength(0); i++)
            {
                if (Languages[i, 0] != "en" && !Directory.Exists(Path.Combine(Folder, Languages[i, 0]))) continue;
                folders.Add(Languages[i, 0]);
                names.Add(Languages[i, 1]);
                notes.Add(Languages[i, 2]);
            }
            list.ClearOptions();
            list.AddOptions(names);
            int current = Math.Max(0, folders.IndexOf(language));
            list.SetValueWithoutNotify(current);
            list.RefreshShownValue();
            note.text = notes[current];
            list.onValueChanged.AddListener(i =>
            {
                chosen = folders[i] == language ? null : folders[i];
                note.text = notes[i];
                settings.SendMessage("SetApplyInteractable");
            });
        }
        catch (Exception e) { Debug.Log("[RuLoc] languages: " + e); }
    }

    // x and y: the top left corner, counted from the top left corner of the window
    static RectTransform Copy(Transform from, string name, RectTransform window, float x, float y, float width, float height)
    {
        var copy = (RectTransform)UnityEngine.Object.Instantiate(from.Find(name), window, false);
        copy.name = "Language " + name;
        var text = copy.GetComponent<TMP_Text>();
        if (text != null) originals.Remove(text); // not the caption it was copied from: Set must not give it that size back
        copy.anchorMin = copy.anchorMax = copy.pivot = new Vector2(0, 1);
        copy.sizeDelta = new Vector2(width, height);
        copy.anchoredPosition = new Vector2(x, -y);
        return copy;
    }

    // The end of Settings.SetApplyInteractable
    public static void LanguageApply() { if (chosen != null && apply != null) apply.interactable = true; }

    // The end of Settings.ApplySettingsChanges; true: the game goes to the main menu, where every caption is made anew
    public static bool ChangeLanguage()
    {
        if (chosen == null) return false;
        language = chosen;
        chosen = null;
        try { File.WriteAllText(LanguageFile, language); }
        catch (Exception e) { Debug.Log("[RuLoc] language: " + e); }
        code.Clear();
        ui.Clear();
        fit.Clear();
        images.Clear();
        lookalikes.Clear();
        sprites.Clear(); // the old pictures stay in memory: they are on the screen until the menu opens
        ready = false;
        Init();
        foreach (var type in new List<RuntimeTypeHandle>(remembering))
        {
            try { Type.GetTypeFromHandle(type).TypeInitializer.Invoke(null, null); }
            catch (Exception e) { Debug.Log("[RuLoc] language: " + e); }
        }
        return true;
    }

    // ---- text

    public static string T(string s)
    {
        Init();
        string translated;
        return s != null && code.TryGetValue(s, out translated) ? translated : s;
    }

    public static string Ui(string s)
    {
        Init();
        AddFallbackFont();
        if (string.IsNullOrEmpty(s)) return s;
        string translated;
        return ui.TryGetValue(s.Replace("\r", "").Trim(), out translated) ? translated : s;
    }

    // Captions stored in scenes. "Submit@Submit Button" is "Submit" inside the object "Submit Button": the same word can need another translation there.
    public static string Caption(string s, TMP_Text field)
    {
        var plain = Ui(s);
        try
        {
            string translated;
            var parent = field.transform.parent;
            if (s != null && parent != null && ui.TryGetValue(s.Replace("\r", "").Trim() + "@" + parent.name, out translated)) return translated;
        }
        catch (Exception e) { Debug.Log("[RuLoc] caption: " + e); }
        return plain;
    }

    public static void Opts(TMP_Dropdown dropdown)
    {
        try
        {
            if (dropdown != null && dropdown.options != null)
                foreach (var option in dropdown.options) option.text = Ui(option.text);
        }
        catch (Exception e) { Debug.Log("[RuLoc] opts: " + e); }
    }

    public static string Asset(string s)
    {
        Init();
        try
        {
            if (!string.IsNullOrEmpty(s))
            {
                var path = Path.Combine(Path.Combine(root, "texts"), Hash(s) + ".txt");
                if (File.Exists(path)) return File.ReadAllText(path, Encoding.UTF8);
            }
        }
        catch (Exception e) { Debug.Log("[RuLoc] asset: " + e); }
        return s;
    }

    // FNV-1a over UTF-16; common/texts.py names the files with the same function
    public static string Hash(string s)
    {
        ulong h = 14695981039346656037UL;
        foreach (char c in s.Replace("\r", "").Trim()) { h ^= c; h *= 1099511628211UL; }
        return h.ToString("x16");
    }

    // ---- caption size: translations are longer, so known captions stay on one line and shrink to their field

    sealed class Original { public float size; public TextWrappingModes wrap; }
    static readonly ConditionalWeakTable<TMP_Text, Original> originals = new ConditionalWeakTable<TMP_Text, Original>();

    static void Apply(TMP_Text field, string text, Original original)
    {
        string rule;
        if (string.IsNullOrEmpty(text) || !fit.TryGetValue(text, out rule)) return;
        var parts = rule.Split(' ');
        float factor = float.Parse(parts[0], CultureInfo.InvariantCulture);
        if (parts[1] == "1") field.textWrappingMode = TextWrappingModes.NoWrap;
        if (factor < 1f) field.fontSize = original.size * factor;
    }

    public static void Fit(TMP_Text field)
    {
        try
        {
            if ((object)field != null) AddMatch(field.font);
            Original original;
            if (field == null || string.IsNullOrEmpty(field.text) || !fit.ContainsKey(field.text) || originals.TryGetValue(field, out original)) return;
            original = new Original { size = field.fontSize, wrap = field.textWrappingMode };
            originals.Add(field, original);
            Apply(field, field.text, original);
        }
        catch (Exception e) { Debug.Log("[RuLoc] fit: " + e); }
    }

    // The game replaces the caption: the field gets its own size and wrapping back.
    public static void Set(TMP_Text field, string text)
    {
        Original original;
        if (!originals.TryGetValue(field, out original)) return;
        try
        {
            field.textWrappingMode = original.wrap;
            field.fontSize = original.size;
            Apply(field, text, original);
        }
        catch (Exception e) { Debug.Log("[RuLoc] set: " + e); }
    }

    // ---- Cyrillic fonts: the closest match for every font of the game, ours (fonts/) or from Windows

    static bool fallbackAdded;
    static readonly HashSet<TMP_FontAsset> seenFonts = new HashSet<TMP_FontAsset>();
    static readonly Dictionary<string, TMP_FontAsset> loadedFonts = new Dictionary<string, TMP_FontAsset>();

    // Start of the game's font name, file; the first match counts.
    static readonly string[,] Matches = {
        { "LiberationSerif-I", "timesi.ttf" }, { "texgyretermes-i", "timesi.ttf" }, { "LiberationSerif", "times.ttf" }, { "texgyretermes", "times.ttf" },
        { "Franklin Gothic Book I", "LibreFranklin-Italic.ttf" }, { "Franklin Gothic Book", "LibreFranklin.ttf" },
        { "Franklin Gothic Medium I", "framdit.ttf" }, { "Franklin", "framd.ttf" },
        { "Optimus", "times.ttf" }, { "Abhaya", "EBGaramond.ttf" }, { "Tango", "tahomabd.ttf" } };

    static TMP_FontAsset LoadFont(string file)
    {
        TMP_FontAsset font;
        if (loadedFonts.TryGetValue(file, out font)) return font;
        var path = Path.Combine(Path.Combine(Path.GetDirectoryName(root), "fonts"), file);
        if (!File.Exists(path)) path = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Fonts), file);
        if (File.Exists(path)) font = TMP_FontAsset.CreateFontAsset(path, 0, 64, 6, GlyphRenderMode.SDFAA, 2048, 2048);
        if (font != null)
        {
            font.name = "RuLoc " + file;
            font.hideFlags = HideFlags.HideAndDontSave;
        }
        Debug.Log("[RuLoc] font " + path + (font == null ? ": not loaded" : ""));
        return loadedFonts[file] = font;
    }

    // For the game's main font, W95FA, and every font without a match.
    static void AddFallbackFont()
    {
        if (fallbackAdded) return;
        fallbackAdded = true; // set first: creating the font calls Ui again
        foreach (var file in new[] { "W95FA-Cyrillic.ttf", "arial.ttf" }) // Arial: for signs that ours does not have
        {
            try
            {
                if (TMP_Settings.fallbackFontAssets == null) TMP_Settings.fallbackFontAssets = new List<TMP_FontAsset>();
                var font = LoadFont(file);
                if (font == null) continue;
                font.TryAddCharacters("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюяІЇЄҐіїєґ«»—–…№“”„’");
                TMP_Settings.fallbackFontAssets.Add(font);
            }
            catch (Exception e) { Debug.Log("[RuLoc] font: " + e); }
        }
    }

    static void AddMatch(TMP_FontAsset font)
    {
        if ((object)font == null || !seenFonts.Add(font) || font == null) return;
        var name = font.name;
        for (int i = 0; i < Matches.GetLength(0); i++)
        {
            if (!name.StartsWith(Matches[i, 0])) continue;
            try
            {
                var match = LoadFont(Matches[i, 1]);
                if (match == null) return;
                if (font.fallbackFontAssetTable == null) font.fallbackFontAssetTable = new List<TMP_FontAsset>();
                font.fallbackFontAssetTable.Insert(0, match);
            }
            catch (Exception e) { Debug.Log("[RuLoc] font: " + e); }
            return;
        }
    }

    // ---- pictures: data/images/<sprite name>@<width>x<height>.png

    // The game writes some sprite names in capitals (MENU), the files are in lower case.
    static readonly HashSet<string> images = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
    static readonly Dictionary<Sprite, Sprite> sprites = new Dictionary<Sprite, Sprite>(); // shortcut: never freed, fine for one play session

    public static Sprite Spr(Sprite original)
    {
        if ((object)original == null) return original;
        Sprite replacement;
        if (sprites.TryGetValue(original, out replacement)) return replacement != null ? replacement : original;
        if (original == null) return original;
        Init();
        if (images.Count == 0) return original;
        try
        {
            var file = FileFor(original);
            replacement = file == null ? null : LoadSprite(original, file);
            sprites[original] = replacement;
            return replacement != null ? replacement : original;
        }
        catch (Exception e)
        {
            Debug.Log("[RuLoc] sprite: " + e);
            return original;
        }
    }

    static string FileFor(Sprite s)
    {
        var size = "@" + Mathf.RoundToInt(s.rect.width) + "x" + Mathf.RoundToInt(s.rect.height);
        List<Lookalike> group;
        if (lookalikes.TryGetValue(s.name + size, out group)) return Pick(s, group);
        if (images.Contains(s.name + size)) return s.name + size;
        // a sprite cut from a sheet is called <picture>_0
        if (s.name.EndsWith("_0") && images.Contains(s.name.Substring(0, s.name.Length - 2) + size)) return s.name.Substring(0, s.name.Length - 2) + size;
        return null;
    }

    static Sprite LoadSprite(Sprite original, string file)
    {
        var texture = new Texture2D(2, 2, TextureFormat.RGBA32, true);
        texture.LoadImage(File.ReadAllBytes(Path.Combine(Path.Combine(root, "images"), file + ".png")), true);
        texture.mipMapBias = -0.5f;
        texture.wrapMode = TextureWrapMode.Clamp;
        texture.filterMode = original.texture.filterMode;
        texture.name = "RuLoc " + file;
        texture.hideFlags = HideFlags.HideAndDontSave;
        float scale = texture.width / original.rect.width; // our pictures may be larger than the originals
        var pivot = new Vector2(original.pivot.x / original.rect.width, original.pivot.y / original.rect.height);
        var sprite = Sprite.Create(texture, new Rect(0, 0, texture.width, texture.height), pivot, original.pixelsPerUnit * scale, 0, SpriteMeshType.FullRect, original.border * scale);
        sprite.name = "RuLoc " + file;
        sprite.hideFlags = HideFlags.HideAndDontSave;
        return sprite;
    }

    // Pictures that share a name and size are told apart by what they look like: 16x8 averages of alpha, then of brightness (common/pack.py).
    sealed class Lookalike { public string file; public byte[] print; }
    static readonly Dictionary<string, List<Lookalike>> lookalikes = new Dictionary<string, List<Lookalike>>(StringComparer.OrdinalIgnoreCase);
    const int Columns = 16, Rows = 8, Cells = Columns * Rows;

    static void LoadLookalikes()
    {
        foreach (var line in Lines("dups.tsv"))
        {
            var column = line.Split('\t');
            if (column.Length < 3) continue;
            var print = new byte[column[2].Length / 2];
            for (int i = 0; i < print.Length; i++) print[i] = Convert.ToByte(column[2].Substring(i * 2, 2), 16);
            List<Lookalike> group;
            if (!lookalikes.TryGetValue(column[0], out group)) lookalikes[column[0]] = group = new List<Lookalike>();
            group.Add(new Lookalike { file = column[1] == "-" ? null : column[1], print = print });
        }
    }

    static string Pick(Sprite sprite, List<Lookalike> group)
    {
        var print = Fingerprint(sprite.texture);
        Lookalike best = null;
        double least = double.MaxValue;
        foreach (var candidate in group)
        {
            double difference = 0;
            for (int i = 0; i < print.Length; i++) difference += Math.Abs(print[i] - candidate.print[i]);
            if (difference < least) { least = difference; best = candidate; }
        }
        Debug.Log("[RuLoc] " + sprite.name + " -> " + (best.file ?? "not translated") + " " + (int)least);
        return best.file;
    }

    static double[] Fingerprint(Texture2D texture)
    {
        int w = texture.width, h = texture.height;
        var target = RenderTexture.GetTemporary(w, h, 0, RenderTextureFormat.ARGB32); // the game's own textures cannot be read directly
        var active = RenderTexture.active;
        Texture2D copy = null;
        try
        {
            Graphics.Blit(texture, target);
            RenderTexture.active = target;
            copy = new Texture2D(w, h, TextureFormat.RGBA32, false);
            copy.ReadPixels(new Rect(0, 0, w, h), 0, 0);
            var pixels = copy.GetPixels32();
            var print = new double[2 * Cells];
            for (int row = 0; row < Rows; row++)
                for (int column = 0; column < Columns; column++)
                {
                    int y0 = h * row / Rows, y1 = h * (row + 1) / Rows, x0 = w * column / Columns, x1 = w * (column + 1) / Columns;
                    double alpha = 0, light = 0;
                    for (int y = y0; y < y1; y++)
                        for (int x = x0; x < x1; x++)
                        {
                            var c = pixels[(h - 1 - y) * w + x]; // Unity counts rows from the bottom
                            alpha += c.a;
                            light += (c.r + c.g + c.b) / 3.0 * c.a / 255;
                        }
                    int n = Math.Max(1, (y1 - y0) * (x1 - x0));
                    print[row * Columns + column] = alpha / n;
                    print[Cells + row * Columns + column] = light / n;
                }
            return print;
        }
        finally
        {
            RenderTexture.active = active;
            RenderTexture.ReleaseTemporary(target);
            if (copy != null) UnityEngine.Object.Destroy(copy);
        }
    }
}
