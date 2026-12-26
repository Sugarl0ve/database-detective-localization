// strs <Scripts.dll> <strs.tsv>: every string in the game's code: method, what it is passed to, text
using System.IO;
using Mono.Cecil;
using Mono.Cecil.Cil;

class Strings
{
    static void Write(TypeDefinition type, StreamWriter output)
    {
        foreach (var method in type.Methods)
            if (method.HasBody)
                foreach (var i in method.Body.Instructions)
                {
                    if (i.OpCode != OpCodes.Ldstr) continue;
                    var next = i.Next == null ? null : i.Next.Operand as MethodReference;
                    var text = ((string)i.Operand).Replace("\\", "\\\\").Replace("\n", "\\n").Replace("\r", "\\r").Replace("\t", "\\t");
                    output.Write(type.FullName + "::" + method.Name + "\t" + (next == null ? "" : next.Name) + "\t" + text + "\n");
                }
        foreach (var nested in type.NestedTypes) Write(nested, output);
    }

    static void Main(string[] args)
    {
        using (var output = new StreamWriter(args[1]))
            foreach (var type in ModuleDefinition.ReadModule(args[0]).Types) Write(type, output);
    }
}
