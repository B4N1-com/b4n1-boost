import java.io.*;
public class Main {
  public static void main(String[] args) throws Exception {
    ProcessBuilder pb = new ProcessBuilder("/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost", "nonexistent-verb-xyz");
    pb.redirectErrorStream(true);
    Process p = pb.start();
    BufferedReader r = new BufferedReader(new InputStreamReader(p.getInputStream()));
    StringBuilder sb = new StringBuilder();
    String line;
    while ((line = r.readLine()) != null) sb.append(line).append("\n");
    p.waitFor();
    String out = sb.toString().trim();
    System.out.println(out.length() > 120 ? out.substring(0,120) : out);
    // expected non-zero; printed above
    System.out.println("OK");
  }
}
