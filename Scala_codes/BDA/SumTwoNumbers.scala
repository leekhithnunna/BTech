object SumTwoNumbers {
  def main(args: Array[String]): Unit = {

    // Import for user input
    val input = scala.io.StdIn

    // Taking input
    print("Enter first number: ")
    val a = input.readInt()

    print("Enter second number: ")
    val b = input.readInt()

    // Calculating sum
    val sum = a + b

    // Output
    println("Sum = " + sum)
  }
}
