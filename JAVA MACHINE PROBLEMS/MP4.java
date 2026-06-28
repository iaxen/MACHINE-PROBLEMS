package MPs;

import java.util.Scanner;

public class MP4 {

    static Scanner inputPAYSLIP = new Scanner(System.in);

    static String employeeID, employeeName, employeePosition, employeeDepartment;
    static double employeeHourlyRate, employeeTotalHoursWorked;
    static double grossPay;
    static double taxWithheld, sssPremium, philhealthPremium, hdmfPremium;
    static double totalDeductions, netPay;

    public static void main (String[] args) {

        GetEmployeeRecord();
        ComputeGrossPay(employeeHourlyRate, employeeTotalHoursWorked);
        ComputeDeductions();
        ComputeNetPay();
        GeneratePayslip();

        inputPAYSLIP.close();
        
    }

    public static void GetEmployeeRecord() {

        System.out.println(" ");
        System.out.print("EMPLOYEE ID                 : ");
        employeeID = inputPAYSLIP.nextLine();
        System.out.print("EMPLOYEE NAME               : ");
        employeeName = inputPAYSLIP.nextLine();
        System.out.print("EMPLOYEE POSITION           : ");
        employeePosition = inputPAYSLIP.nextLine();
        System.out.print("EMPLOYEE DEPARTMENT         : ");
        employeeDepartment = inputPAYSLIP.nextLine();
        System.out.print("EMPLOYEE HOURLY RATE        : ");
        employeeHourlyRate = inputPAYSLIP.nextDouble();
        System.out.print("EMPLOYEE TOTAL HOURS WORKED : ");
        employeeTotalHoursWorked = inputPAYSLIP.nextDouble();
        System.out.print("TAX WITHHELD                : ");
        taxWithheld = inputPAYSLIP.nextDouble();
        System.out.print("SSS PREMIUM                 : ");
        sssPremium = inputPAYSLIP.nextDouble();
        System.out.print("PHILHEALTH PREMIUM          : ");
        philhealthPremium = inputPAYSLIP.nextDouble();
        System.out.print("HDMF PREMIUM                : ");
        hdmfPremium = inputPAYSLIP.nextDouble();
        System.out.println(" ");

    }
    public static void ComputeGrossPay(double employeeHourlyRate, double employeeTotalHoursWorked) {
    grossPay = employeeHourlyRate * employeeTotalHoursWorked;

    }
    public static void ComputeDeductions() {
    totalDeductions = taxWithheld + sssPremium + philhealthPremium + hdmfPremium;

    }
    public static void ComputeNetPay() {
    netPay = grossPay - totalDeductions;

    }
    public static void GeneratePayslip() {

        System.out.println(" ");
        System.out.println("=========================================");
        System.out.println("  PAYSLIP FOR THE MONTH OF JANUARY 2026  ");
        System.out.println(" ");
        System.out.println("EMPLOYEE ID           : " + employeeID);
        System.out.println("EMPLOYEE NAME         : " + employeeName);
        System.out.println("EMPLOYEE POSITION     : " + employeePosition);
        System.out.println("EMPLOYEE DEPARTMENT   : " + employeeDepartment);
        System.out.println(" ");

        System.out.println("=========================================");
        System.out.println("                EARNINGS                 ");
        System.out.println(" ");
        System.out.printf("BASIC PAY             : %,.2f\n", grossPay);
        System.out.println(" ");

        System.out.println("=========================================");
        System.out.println("               DEDUCTIONS                ");
        System.out.println(" ");  
        System.out.printf("TAX WITHHELD          : %,.2f\n", taxWithheld);
        System.out.printf("SSS PREMIUM           : %,.2f\n", sssPremium);
        System.out.printf("PHILHEALTH PREMIUM    : %,.2f\n", philhealthPremium);
        System.out.printf("HDMF PREMIUM          : %,.2f\n", hdmfPremium);
        System.out.println(" ");

        System.out.println("=========================================");
        System.out.println("                  TOTAL                  ");
        System.out.println(" ");
        System.out.printf("TOTAL EARNINGS        : %,.2f\n", grossPay);
        System.out.printf("TOTAL DEDUCTIONS      : %,.2f\n", totalDeductions);
        System.out.printf("NET PAY               : %,.2f\n", netPay);
        System.out.println(" ");
        System.out.println("=========================================");
        
    }

}