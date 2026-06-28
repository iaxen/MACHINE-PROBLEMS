package MPs;

import java.util.Scanner;

public class MP5ComputeBMI {
    
    public static void main (String[] args) {

        Scanner inputBMI = new Scanner(System.in);

        System.out.println(" ");
        System.out.println("=======================================");
        System.out.println("BMI CALCULATOR");
        System.out.println("=======================================");

        System.out.print("ENTER WEIGHT IN KILOGRAMS (KG) : ");
        double weight = inputBMI.nextDouble();
        System.out.print("ENTER HEIGHT IN METERS (M)     : ");
        double height = inputBMI.nextDouble();

        System.out.println("\n=======================================");
        System.out.println("INFORMATION ENTERED");
        System.out.println("=======================================");
        System.out.println("WEIGHT : " + weight);
        System.out.println("HEIGHT : " + height);
        System.out.println("=======================================");
        System.out.println("CALCULATED RESULTS");
        System.out.println("=======================================");

        double bmi = weight / (height * height);
        System.out.printf("BMI : %.1f%n", bmi);

        if (bmi < 18.5) {
            System.out.println("BMI CATEGORY : UNDERWEIGHT\n");
        } else if (bmi >= 18.5 && bmi < 25) {
            System.out.println("BMI CATEGORY : NORMAL WEIGHT\n");
        } else if (bmi >= 25 && bmi < 30) {
            System.out.println("BMI CATEGORY : OVERWEIGHT\n");
        } else {
            System.out.println("BMI CATEGORY : OBESITY\n");
        }

        System.out.print("DO YOU WISH TO CALCULATE NEW BMI? (1-YES/2-NO) : ");
        int choice = inputBMI.nextInt();

        if  (choice == 1) {
            main(args);
        } else {
            System.out.println("EXIT!\n");
        }

        inputBMI.close();
    }
}