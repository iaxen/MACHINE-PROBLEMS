package MPs;
import java.util.Scanner;
public class MP6 {

    static Scanner getInfo = new Scanner(System.in);

    static int[] array;
    static int sum = 0;
    static int evenCount = 0;
    static int oddCount = 0;


    public static void main(String[] args) {
        
        getArraySize();
        fillArray(array);
        getScore();
 
    }

    public static void getArraySize() {
        System.out.print("Enter the size of the array: ");
        int size = getInfo.nextInt();
        array = new int[size];
    }
    
    public static void fillArray(int[] array) {
        for (int i = 0; i < array.length; i++) {
            System.out.print("Enter Score " + (i + 1) + ": ");
            array[i] = getInfo.nextInt();
        }
    }

    public static void getScore() {

        for (int i = 0; i < array.length; i++) {
            sum += array[i];
            if (array[i] % 2 == 0) {
                evenCount++;
            } else {
                oddCount++;
            }
        }

        System.out.println(" ");
        double average = (double) sum / array.length;
        System.out.println("Sum: " + sum);
        System.out.println("Average: " + average);
        System.out.println("Even count: " + evenCount);
        System.out.println("Odd count: " + oddCount);
    }
}