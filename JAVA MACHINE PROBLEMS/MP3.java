package MPs;

import java.util.Scanner;

public class MP3{
    public static void main (String[] args) {
        Scanner inputPHP = new Scanner(System.in);

        System.out.println("  ");
        System.out.print("ENTER PESO AMOUNT: ");
        int peso = inputPHP.nextInt();
        int PHP = peso;

        System.out.println("  ");
        System.out.println("THOUSAND PESO COUNT     : " + (peso / 1000)); peso %= 1000;
        System.out.println("FIVE HUNDRED PESO COUNT : " + (peso / 500));  peso %= 500;
        System.out.println("TWO HUNDRED PESO COUNT  : " + (peso / 200));  peso %= 200;
        System.out.println("HUNDRED PESO COUNT      : " + (peso / 100));  peso %= 100;
        System.out.println("FIFTY PESO COUNT        : " + (peso / 50));   peso %= 50;
        System.out.println("TWENTY PESO COUNT       : " + (peso / 20));   peso %= 20;
        System.out.println("ONE PESO COUNT          : " + (peso / 1));
        System.out.println("  ");

        System.out.println("  ");
        System.out.println("FOREIGN EXCHANGE RATE :");
        System.out.println("COUNTRY        CURRENCY        PHP EQUIVALENT");
        System.out.printf("USA            USD             %,.3f%n", + (PHP * 0.01683845));
        System.out.printf("JAPAN          JPY             %,.3f%n", + (PHP * 2.66400388));
        System.out.printf("UK             GBP             %,.3f%n", + (PHP * 0.01258390));
        System.out.printf("HONGKONG       HKD             %,.3f%n", + (PHP * 0.13129183));
        System.out.printf("CANADA         CAD             %,.3f%n", + (PHP * 0.02343309));
        System.out.printf("SINGAPORE      SGD             %,.3f%n", + (PHP * 0.02170081));
        System.out.printf("UAE            AED             %,.3f%n", + (PHP * 0.06183924));
        System.out.printf("EUROPE         EUR             %,.3f%n", + (PHP * 0.01450888));
        System.out.printf("BAHRAIN        BHD             %,.3f%n", + (PHP * 0.00633126));
        System.out.printf("KSA            SAR             %,.3f%n", + (PHP * 0.06314422));
        System.out.println("  ");
        inputPHP.close();
    }
}
