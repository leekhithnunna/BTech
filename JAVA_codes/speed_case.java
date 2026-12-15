import java.util.Scanner;
public class speed_case{
    public static void main(String[] args) {
        int speed, distance, time;
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter the distance");
        distance = sc.nextInt();
        System.out.println("Enter the time");
        time = sc.nextInt();
        speed =  distance/time;
        System.out.println("Your speed is" +speed+ "km/hr");
        if (speed >= 80) {
            System.out.println("You are driving over the limit.");
        } else {
            System.out.println("You are not driving over the limit.");
        };
    }
}
