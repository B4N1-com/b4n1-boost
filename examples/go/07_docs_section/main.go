package main
import ("fmt";"os";"os/exec";"strings")
func main(){
  bin:="/home/b4n1/B4N1-Frameworks/private-repos/b4n1-boost/target/release/b4n1-boost"
  out,err:=exec.Command(bin,"docs", "--section", "quickstart").CombinedOutput()
  if err!=nil{fmt.Fprintln(os.Stderr,err,string(out));os.Exit(1)}
  s:=strings.TrimSpace(string(out))
  fmt.Println(s[:min(len(s),120)])
  fmt.Println("OK")
}
func min(a,b int)int{if a<b{return a};return b}
