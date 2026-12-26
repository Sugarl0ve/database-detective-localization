// PatchTest <folder with the original DLLs> <folder for the patched DLLs>: runs the patcher the way BepInEx does.
// Fails when a hook or a translated string is no longer in the game, or when DLLs are patched twice.
using System;
using System.IO;
using System.Linq;
using Mono.Cecil;

class PatchTest
{
    static int Main(string[] args)
    {
        var resolver = new DefaultAssemblyResolver();
        resolver.AddSearchDirectory(args[0]);
        Patcher.Initialize();
        AssemblyDefinition last = null;
        foreach (var file in Patcher.TargetDLLs)
        {
            last = AssemblyDefinition.ReadAssembly(Path.Combine(args[0], file), new ReaderParameters { AssemblyResolver = resolver });
            Patcher.Patch(last);
            last.Write(Path.Combine(args[1], file));
        }
        var problems = Patcher.Problems().ToList();
        try { Patcher.Patch(last); problems.Add("a patched DLL was patched again"); }
        catch (Exception) { }
        problems.ForEach(Console.WriteLine);
        Console.WriteLine(problems.Count == 0 ? "patcher: ok" : "patcher: FAILED");
        return problems.Count;
    }
}
