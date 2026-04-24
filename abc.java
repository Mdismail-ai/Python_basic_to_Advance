import java.util.Arrays;
import java.util.Scanner;

class abc{

    public static void reverse(int a []){
       for(int i = 0 ; i <a.length/2 ; i++){
          int temp = a[i];
          a[i] = a[a.length-1-i];
          a[a.length-1-i] =temp ;
       }
   }
   public static void main(String []args){
    System.out.println("Hello bother i am Mohammed ");
    Scanner sc = new Scanner (System.in);
    int a = sc.nextInt();
    sc.close();
    System.out.println((int)'A');
System.out.println(a);

    int [] b = {1,242,435,32532,52,6,45,345};
    reverse(b);
    System.out.println(Arrays.toString(b));
   }
  
}
