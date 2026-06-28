package PreFinal;

import java.util.Scanner;

public class Bank {

    static Scanner keyBoard = new Scanner(System.in);

    static String name, accno, email;
    static Double deposit, widraw;
    static Double inbalance;
    static Double totalbalance, balanceleft, newBalance;

    public static void main (String[] args) {

        Details();
        Widraw();
        Deposit();

    }

static void Details() {

    System.out.println ("__________________________________________________");
    System.out.println (" ");
    System.out.print("ENTER NAME             : ");
    name = keyBoard.nextLine();
    System.out.print("ENTER ACCOUNT NO       : ");
    accno = keyBoard.nextLine();
    System.out.print("ENTER EMAIL            : ");
    email = keyBoard.nextLine();
    System.out.print("ENTER INITIAL BALANCE  : ");
    inbalance = keyBoard.nextDouble();
    System.out.println (" ");

    System.out.println ("__________________________________________________");
    System.out.println ("ACCOUNT DETAILS"); 
    System.out.println (" "); 
    System.out.println ("ACCOUNT NAME           : " +  name );
    System.out.println ("ACCOUNT NO             : " +  accno );
    System.out.println ("ACCOUNT EMAIL          : " +  email );
    System.out.printf ("AVAILABLE BALANCE      : %,.2f\n",   inbalance );
    System.out.println (" ");
}

static void Widraw() {

    System.out.println ("__________________________________________________\n");
    System.out.print("INPUT WIDRAW AMOUNT : ");
    widraw = keyBoard.nextDouble();
     
    balanceleft = inbalance - widraw;

    System.out.println (" ");
    System.out.println ("ACCOUNT NAME           : " +  name );
    System.out.println ("ACCOUNT NO             : " +  accno );
    System.out.println ("ACCOUNT EMAIL          : " +  email );
    System.out.printf ("AVAILABLE BALANCE      : %,.2f\n", balanceleft);
    System.out.println (" ");



}

static void Deposit() {

    System.out.println ("__________________________________________________\n");
    System.out.print("INPUT DEPOSIT AMOUNT : ");
    deposit = keyBoard.nextDouble();

    newBalance = balanceleft + deposit;

    System.out.println (" ");
    System.out.println ("ACCOUNT NAME           : " +  name );
    System.out.println ("ACCOUNT NO             : " +  accno );
    System.out.println ("ACCOUNT EMAIL          : " +  email );
    System.out.printf ("AVAILABLE BALANCE      : %,.2f\n", newBalance);
    System.out.println (" ");
    

    }    

}
