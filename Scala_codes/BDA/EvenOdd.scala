object EvenOdd {
  def main(args: Array[String]): Unit = {
    val nums = List(1,2,3,4,5)

    val even = nums.filter(_ % 2 == 0)
    val odd = nums.filter(_ % 2 != 0)

    println("Even: " + even)
    println("Odd: " + odd)
  }
}
