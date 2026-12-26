// BepInEx preloader patcher: while the game starts, makes its DLLs call RuLoc.dll. The files on disk stay as they are.
// Lives in BepInEx/patchers/DatabaseDetectiveLoc next to RuLoc.dll (BepInEx finds it there for the game) and one folder per language.
// The patch is the same for every language, RuLoc chooses it while the game runs.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using Mono.Cecil;
using Mono.Cecil.Cil;
using Mono.Cecil.Rocks;

public static class Patcher
{
    // Their strings are data (names, table columns, keys), not captions.
    static readonly string[] DataClasses = {
        "Level0", "Level1", "Level2", "Level3", "Level4", "Level5", "Level8", "Level9", "WikiLevel", "UniversityLevel", "DamageLogGenerator",
        "CreateTables", "CreateTablesHelpers", "PanelControls", "InternetHistory", "InternetHistoryManager", "CreateInternetHistory", "Icon", "Save",
        "SuspectAppearance", "ArrestPanel", "PlayerPrefsManager", "ChapterButton", "ReadOnlyTables", "QueryInputUtils" };
    static readonly string[] FileNameMethods = { "GetMessageNameFromCode", "GetFileName" };
    static readonly string[] KeyConsumers = { "Animator.Play", "Animator.SetBool", "Transform.Find", "GameObject.Find", "InputActionAsset.get_Item", "Debug.Log" };

    // Message titles and "Internet History" reach the player through other hooks, so no string in the code matches them.
    static readonly string[] NotInCode = {
        "Internet History", "This is not a joke", "WHAT ARE YOU DOING", "Leaving early", "Very funny", "Goodbye", "Goodbye Again", "Good game", "Bad game",
        "Publish the truth", "WE NEED TO TALK", "Fail", "I need their REAL name" };
    // Every hook must be found this many times; fewer means that the game was updated and part of it would stay English.
    static readonly Dictionary<string, int> Expected = new Dictionary<string, int> { { "ASSET", 4 }, { "TITLE", 1 }, { "MESSAGE", 1 }, { "CLUE", 4 }, { "SUBTITLE", 1 }, { "STATIC", 4 }, { "SETTINGS", 1 } };
    static readonly Dictionary<string, int> found = new Dictionary<string, int>();

    static readonly string folder = Path.GetDirectoryName(typeof(Patcher).Assembly.Location);
    static TypeDefinition ruLoc;

    // BepInEx calls TargetDLLs, Initialize, Patch for every DLL, then Finish.
    public static IEnumerable<string> TargetDLLs
    {
        get { return new[] { "Scripts.dll", "Assembly-CSharp.dll", "Unity.TextMeshPro.dll", "UnityEngine.UI.dll" }; }
    }

    public static void Initialize()
    {
        ruLoc = ModuleDefinition.ReadModule(new MemoryStream(File.ReadAllBytes(Path.Combine(folder, "RuLoc.dll")))).GetType("RuLoc");
    }

    public static void Patch(AssemblyDefinition assembly)
    {
        var module = assembly.MainModule;
        if (module.AssemblyReferences.Any(r => r.Name == "RuLoc"))
            throw new Exception(assembly.Name.Name + " already has an older version of the translation in it: check the game files in Steam first");
        switch (assembly.Name.Name)
        {
            case "Scripts": PatchScripts(module); PatchSettings(module); break;
            case "Assembly-CSharp": PatchSubtitles(module); break;
            case "Unity.TextMeshPro": PatchTextMeshPro(module); break;
            case "UnityEngine.UI": PatchUi(module); break;
        }
    }

    public static void Finish()
    {
        foreach (var problem in Problems()) Trace.TraceWarning("Translation: " + problem);
    }

    // What an update of the game has changed; the rest of the translation still works.
    public static IEnumerable<string> Problems()
    {
        return missing.Select(key => "not in the game any more: " + key.Replace("\n", "\\n"))
            .Concat(Expected.Where(e => Count(e.Key) != e.Value).Select(e => e.Key + " hooks: found " + Count(e.Key) + ", expected " + e.Value));
    }

    static List<string> missing = new List<string>();

    static int Count(string hook) { int n; return found.TryGetValue(hook, out n) ? n : 0; }

    static void Found(string hook)
    {
        found[hook] = Count(hook) + 1;
    }

    static string Unescape(string s) { return Regex.Replace(s, @"\\(.)", m => m.Groups[1].Value == "n" ? "\n" : m.Groups[1].Value == "t" ? "\t" : m.Groups[1].Value); }

    static MethodReference Hook(ModuleDefinition module, string name) { return module.ImportReference(ruLoc.Methods.First(m => m.Name == name)); }

    static IEnumerable<TypeDefinition> WithNested(IEnumerable<TypeDefinition> types) { return types.SelectMany(t => new[] { t }.Concat(WithNested(t.NestedTypes))); }

    static MethodDefinition Method(ModuleDefinition module, string type, string name) { return module.GetType(type).Methods.First(m => m.Name == name); }

    static void Prepend(MethodDefinition method, params Instruction[] code)
    {
        var first = method.Body.Instructions[0];
        foreach (var i in code) method.Body.GetILProcessor().InsertBefore(first, i);
    }

    static void CallAfter(MethodDefinition method, Instruction i, MethodReference hook)
    {
        var il = method.Body.GetILProcessor();
        il.InsertAfter(i, il.Create(OpCodes.Call, hook));
    }

    static void CallBefore(MethodDefinition method, Instruction i, MethodReference hook)
    {
        var il = method.Body.GetILProcessor();
        il.InsertBefore(i, il.Create(OpCodes.Call, hook));
    }

    // argument = hook(argument)
    static void ReplaceArgument(MethodDefinition method, int index, MethodReference hook)
    {
        var il = method.Body.GetILProcessor();
        var p = method.Parameters[index];
        Prepend(method, il.Create(OpCodes.Ldarg, p), il.Create(OpCodes.Call, hook), il.Create(OpCodes.Starg, p));
    }

    static void Append(MethodDefinition method, params Instruction[] added)
    {
        var il = method.Body.GetILProcessor();
        var end = method.Body.Instructions.Last();
        if (end.OpCode != OpCodes.Ret) throw new Exception(method.FullName + " does not end with ret");
        end.OpCode = OpCodes.Nop; // keeps the jumps to the end of the method
        foreach (var i in added) il.Append(i);
        il.Append(il.Create(OpCodes.Ret));
    }

    // this.field = hook(this.field)
    static void ReplaceField(MethodDefinition method, FieldReference field, MethodReference hook)
    {
        var il = method.Body.GetILProcessor();
        var code = new List<Instruction> { il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldfld, field) };
        if (hook.Parameters.Count == 2) code.Add(il.Create(OpCodes.Ldarg_0)); // the hook also wants the object
        code.Add(il.Create(OpCodes.Call, hook));
        code.Add(il.Create(OpCodes.Stfld, field));
        Prepend(method, code.ToArray());
    }

    static bool Calls(Instruction i, string name, string type = null)
    {
        var m = i.Operand as MethodReference;
        return m != null && m.Name == name && (type == null || m.DeclaringType.Name == type);
    }

    static void PatchScripts(ModuleDefinition module)
    {
        var keys = new HashSet<string>(Directory.GetFiles(folder, "code.tsv", SearchOption.AllDirectories).SelectMany(File.ReadAllLines)
            .Where(l => l.Contains('\t')).Select(l => Unescape(l.Substring(0, l.IndexOf('\t')))));
        MethodReference t = Hook(module, "T"), asset = Hook(module, "Asset");
        var used = new HashSet<string>();
        foreach (var type in WithNested(module.Types))
        {
            var outer = type;
            while (outer.DeclaringType != null) outer = outer.DeclaringType;
            if (outer.Name == "InternetHistoryManager" || outer.Name == "Save") continue;
            foreach (var method in type.Methods.Where(m => m.HasBody && !FileNameMethods.Contains(m.Name)))
            {
                var remembers = method.Name == ".cctor" && type.Name == "HintManager"; // reads a translated file
                method.Body.SimplifyMacros();
                foreach (var i in method.Body.Instructions.ToArray())
                    if (i.OpCode == OpCodes.Ldstr && keys.Contains((string)i.Operand) && IsCaption(outer.Name, i))
                    {
                        used.Add((string)i.Operand);
                        CallAfter(method, i, t);
                        remembers |= method.Name == ".cctor";
                    }
                if (remembers) PatchStatic(type, method);
                PatchSpecial(outer.Name, method, t, asset);
                method.Body.OptimizeMacros();
            }
        }
        missing = keys.Except(used).Except(NotInCode).ToList();
    }

    // Static fields with translated text: RuLoc fills them again after a change of the language.
    static void PatchStatic(TypeDefinition type, MethodDefinition constructor)
    {
        foreach (var field in type.Fields) field.IsInitOnly = false; // compiled code keeps the first value of a read-only field
        var il = constructor.Body.GetILProcessor();
        Prepend(constructor, il.Create(OpCodes.Ldtoken, type), il.Create(OpCodes.Call, Hook(type.Module, "Remember")));
        Found("STATIC");
    }

    // The language list in the settings window. Changing it leaves for the main menu the way the game's own "Log Off" does.
    static void PatchSettings(ModuleDefinition module)
    {
        var settings = module.GetType("Settings");
        if (settings == null) return;
        Func<string, MethodDefinition> method = name => settings.Methods.FirstOrDefault(m => m.Name == name);
        Func<string, FieldDefinition> field = name => settings.Fields.FirstOrDefault(f => f.Name == name);
        MethodDefinition awake = method("Awake"), changed = method("SetApplyInteractable"), apply = method("ApplySettingsChanges"), fade = method("FadeOut");
        FieldDefinition button = field("applySettingsButton"), switcher = field("sceneSwitcher"), canvas = field("canvas");
        var leave = switcher == null ? null : switcher.FieldType.Resolve().Methods.FirstOrDefault(m => m.Name == "SwitchScene" && m.Parameters.Count == 1);
        if (new object[] { awake, changed, apply, fade, button, canvas, leave }.Contains(null)) return;

        var il = awake.Body.GetILProcessor();
        Append(awake, il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldfld, button), il.Create(OpCodes.Call, Hook(module, "AddLanguages")));
        il = changed.Body.GetILProcessor();
        Append(changed, il.Create(OpCodes.Call, Hook(module, "LanguageApply")));
        il = apply.Body.GetILProcessor();
        var stay = il.Create(OpCodes.Nop);
        Append(apply, il.Create(OpCodes.Call, Hook(module, "ChangeLanguage")), il.Create(OpCodes.Brfalse, stay),
            il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldfld, switcher), il.Create(OpCodes.Ldc_R4, 3f), il.Create(OpCodes.Callvirt, leave),
            il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Ldfld, canvas), il.Create(OpCodes.Call, fade), stay);
        Found("SETTINGS");
    }

    static bool IsCaption(string type, Instruction i)
    {
        // of the data classes only Level8 has captions: the long company descriptions
        if (DataClasses.Contains(type) && !(type == "Level8" && ((string)i.Operand).Length > 45)) return false;
        var consumer = i.Next == null ? null : i.Next.Operand as MethodReference;
        if (consumer == null) return true;
        var name = consumer.DeclaringType.Name + "." + consumer.Name;
        return !KeyConsumers.Contains(name) && !name.StartsWith("InputAction");
    }

    static void PatchSpecial(string type, MethodDefinition method, MethodReference t, MethodReference asset)
    {
        var code = method.Body.Instructions.ToArray();
        if (type == "ResourcesManager")
        {
            foreach (var i in code.Where(i => Calls(i, "get_text", "TextAsset"))) { CallAfter(method, i, asset); Found("ASSET"); }
            // a message title is its file name: only what is shown gets translated
            if (method.Name == "GetAudioMessage")
                foreach (var i in code.Where(i => i.OpCode == OpCodes.Stfld && ((FieldReference)i.Operand).Name == "title")) { CallBefore(method, i, t); Found("TITLE"); }
        }
        if (type == "MessageSpawner" && method.Name == "AddLevelStartMessage" && method.Parameters[0].ParameterType.FullName == "System.String")
        {
            ReplaceArgument(method, 0, t);
            Found("MESSAGE");
        }
        if (type == "ClueExplorer")
        {
            foreach (var i in code.Where(i => Calls(i, "ToTitleCase"))) { CallAfter(method, i, t); Found("CLUE"); }
            foreach (var i in code.Where(i => Calls(i, "AddTaskbar"))) { CallBefore(method, i, t); Found("CLUE"); }
            if (method.Name == "SetClueName") { ReplaceArgument(method, 1, t); Found("CLUE"); }
        }
    }

    static void PatchSubtitles(ModuleDefinition module)
    {
        var asset = Hook(module, "Asset");
        foreach (var method in module.GetType("SRTParser").Methods.Where(m => m.HasBody))
        {
            method.Body.SimplifyMacros();
            foreach (var i in method.Body.Instructions.ToArray().Where(i => Calls(i, "get_text", "TextAsset"))) { CallAfter(method, i, asset); Found("SUBTITLE"); }
            method.Body.OptimizeMacros();
        }
    }

    static void PatchTextMeshPro(ModuleDefinition module)
    {
        var text = module.GetType("TMPro.TMP_Text").Fields.First(f => f.Name == "m_text");
        foreach (var type in new[] { "TMPro.TextMeshProUGUI", "TMPro.TextMeshPro" })
        {
            var awake = Method(module, type, "Awake");
            var il = awake.Body.GetILProcessor();
            ReplaceField(awake, text, Hook(module, "Caption"));
            Append(awake, il.Create(OpCodes.Ldarg_0), il.Create(OpCodes.Call, Hook(module, "Fit")));
        }
        var setText = Method(module, "TMPro.TMP_Text", "set_text");
        var set = setText.Body.GetILProcessor();
        Prepend(setText, set.Create(OpCodes.Ldarg_0), set.Create(OpCodes.Ldarg_1), set.Create(OpCodes.Call, Hook(module, "Set")));
        var dropdown = Method(module, "TMPro.TMP_Dropdown", "Awake");
        var opts = dropdown.Body.GetILProcessor();
        Prepend(dropdown, opts.Create(OpCodes.Ldarg_0), opts.Create(OpCodes.Call, Hook(module, "Opts")));
    }

    static void PatchUi(ModuleDefinition module)
    {
        var sprite = module.GetType("UnityEngine.UI.Image").Fields.First(f => f.Name == "m_Sprite");
        ReplaceField(Method(module, "UnityEngine.UI.Image", "OnEnable"), sprite, Hook(module, "Spr"));
        var setSprite = Method(module, "UnityEngine.UI.Image", "set_sprite");
        var il = setSprite.Body.GetILProcessor();
        Prepend(setSprite, il.Create(OpCodes.Ldarg_1), il.Create(OpCodes.Call, Hook(module, "Spr")), il.Create(OpCodes.Starg_S, setSprite.Parameters[0]));
    }
}
