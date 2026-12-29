using System.Diagnostics;
var psi = new ProcessStartInfo("/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost") { RedirectStandardOutput = true, RedirectStandardError = true, UseShellExecute = false };
psi.ArgumentList.Add(@"license");
psi.ArgumentList.Add(@"status");
var p = Process.Start(psi)!;
string output = p.StandardOutput.ReadToEnd();
p.WaitForExit();
Console.WriteLine(output.Trim().Length > 120 ? output.Trim().Substring(0,120) : output.Trim());
Console.WriteLine("OK");
