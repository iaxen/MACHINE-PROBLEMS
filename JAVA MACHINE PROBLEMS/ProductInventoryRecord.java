package PreFinal;

import java.util.Scanner;

public class ProductInventoryRecord {

    static Scanner inputRECORD = new Scanner(System.in);

    static String productid, productname, description, suppliername;
    static double unitprice, totalamount;
    static int qtyonhand, orderquantity, newqtyonhand;
    

    public static void main (String[] args) {

        CreateInventoryrecord();
        OrderTransaction();
        DisplayinvetoryRecord();

    }

    static void CreateInventoryrecord () {

        System.out.println(" ");
        System.out.print("ENTER PRODUCT ID    : ");
        productid = inputRECORD.nextLine();
        System.out.print("ENTER PRODUCT NAME  : ");
        productname = inputRECORD.nextLine();
        System.out.print("ENTER DESCRIPTION   : ");
        description = inputRECORD.nextLine();
        System.out.print("ENTER SUPPLIER NAME : ");
        suppliername = inputRECORD.nextLine();

        System.out.print("ENTER UNIT PRICE    : ");
        unitprice = inputRECORD.nextDouble();

        System.out.print("ENTER QTY ON HAND   : ");
        qtyonhand = inputRECORD.nextInt();
        System.out.println(" ");
    

    }

    static void OrderTransaction() {

        System.out.println("ORDER QUANTITY");
        System.out.print("ENTER ORDER QUANTITY : ");
        orderquantity = inputRECORD.nextInt();
        
        newqtyonhand = qtyonhand - orderquantity;
        totalamount = orderquantity * unitprice;

    }

    static void DisplayinvetoryRecord() {

        System.out.println("\n_______________________________");
        System.out.println("PRODUCT RECORD");

        System.out.println("PRODUCT ID     : " + productid );
        System.out.println("PRODUCT NAME   : " + productname );
        System.out.println("DESCRIPTION    : " + description );
        System.out.println("SUPPLIER NAME  : " + suppliername );
        System.out.printf("UNIT PRICE     : %,.2f\n",  unitprice );
        System.out.println("QTY ON HAND    : " + qtyonhand );
        System.out.println(" ");
        
        System.out.println("_______________________________");
        System.out.println("ORDER TRANSACTION");

        System.out.println("ORDER QTY      : " + orderquantity );
        System.out.printf("TOTAL AMOUNT   : %,.2f\n",  totalamount );
        System.out.println("QTY ON HAND    : " + newqtyonhand );
        System.out.println(" ");
        System.out.println("_______________________________");
        System.out.println("THANK YOU FOR YOUR PURCHASE!\n");
        
    }

}