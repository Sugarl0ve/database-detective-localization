using Mono.Cecil;using Mono.Cecil.Cil;using System;
class P{static void V(TypeDefinition t){foreach(var m in t.Methods)if(m.HasBody)foreach(var i in m.Body.Instructions)if(i.OpCode==OpCodes.Ldstr){
 var n=i.Next; string c=n!=null&&n.Operand is MethodReference?((MethodReference)n.Operand).Name:"";
 Console.WriteLine(t.FullName+"::"+m.Name+"\t"+c+"\t"+((string)i.Operand).Replace("\\","\\\\").Replace("\n","\\n").Replace("\r","\\r").Replace("\t","\\t"));}
 foreach(var x in t.NestedTypes)V(x);}
static void Main(string[] a){foreach(var t in ModuleDefinition.ReadModule(a[0]).Types)V(t);}}
