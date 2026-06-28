package MPs;

import java.util.Scanner;

public class MP2 {
    public static void main (String[] args) {
        Scanner inputPHP = new Scanner(System.in);

        System.out.println("  ");
        System.out.print("ENTER PESO AMOUNT: ");
        int peso = inputPHP.nextInt();

        System.out.println("  ");
        System.out.println("THOUSAND PESO COUNT     : " + (peso / 1000)); peso %= 1000;
        System.out.println("FIVE HUNDRED PESO COUNT : " + (peso / 500));  peso %= 500;
        System.out.println("TWO HUNDRED PESO COUNT  : " + (peso / 200));  peso %= 200;
        System.out.println("HUNDRED PESO COUNT      : " + (peso / 100));  peso %= 100;
        System.out.println("FIFTY PESO COUNT        : " + (peso / 50));   peso %= 50;
        System.out.println("TWENTY PESO COUNT       : " + (peso / 20));   peso %= 20;
        System.out.println("ONE PESO COUNT          : " + (peso / 1));
        System.out.println("  ");
        inputPHP.close();
    }
}
