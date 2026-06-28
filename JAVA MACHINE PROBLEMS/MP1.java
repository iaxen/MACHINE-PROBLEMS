package MPs;

import java.util.Scanner;

public class MP1 {
    
    public static void main (String[] args) {

        System.out.println("  ");
        Scanner inputText = new Scanner(System.in);
        System.out.print("INPUT STUDENT NO: ");
        String studentno = inputText.nextLine();
        System.out.print("INPUT STUDENT NAME: ");
        String studentname = inputText.nextLine();
        System.out.print("INPUT STUDENT COURSE: ");
        String studentcourse = inputText.nextLine();

        System.out.print("INPUT PRELIM RAW GRADE: ");
        double prelim = inputText.nextDouble();
        System.out.print("INPUT MIDTERM RAW GRADE: ");
        double midterm = inputText.nextDouble();
        System.out.print("INPUT PRE FINAL RAW GRADE: ");
        double prefinal = inputText.nextDouble();
        System.out.print("INPUT FINAL RAW GRADE: ");
        double Finals = inputText.nextDouble();

        double nMidterm = prelim * 0.3 + midterm * 0.7;
        double nPrefinal = nMidterm * 0.3 + prefinal * 0.7;
        double nFinal = nPrefinal * 0.3 + Finals * 0.7;

        System.out.println("|");
        System.out.println("STUDENT NO: " + studentno);
        System.out.println("STUDENT NAME: " + studentname);
        System.out.println("STUDENT COURSE: " + studentcourse);

        System.err.printf("NEW MIDTERM GRADE: %.2f%n", nMidterm);
        System.out.printf("NEW PRE FINAL GRADE: %.2f%n", nPrefinal);
        System.out.printf("NEW FINAL GRADE: %.2f%n", nFinal);
        
        System.out.println("HI " + studentname + ", YOUR FINAL GRADE FOR CC103 SUBJECT IS " + String.format("%.2f", nFinal));
        System.out.println(" ");
        inputText.close();

    }
}
