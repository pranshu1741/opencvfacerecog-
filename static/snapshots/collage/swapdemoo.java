import java.util.*;

class swapdemoo {
    int a, b;

    public static void main(String k[]) {
        Scanner sc = new Scanner(System.in);
        swapdemo object = new swapdemo();  // ✅ corrected here

        System.out.println("Enter two numbers:");
        object.a = sc.nextInt();
        object.b = sc.nextInt();

        // Swapping logic
        object.a = object.a + object.b;
        object.b = object.a - object.b;
        object.a = object.a - object.b;

        System.out.println("After swapping: a = " + object.a + ", b = " + object.b);
        System.out.println("Sum of two numbers = " + (object.a + object.b));
    }
}
