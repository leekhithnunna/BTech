object RectangleAreaCalculator {
  def main(args: Array[String]): Unit = {
    val length = 40
    val breadth = 20
    val area = calculateArea(length, breadth)
    println(s"The area of the rectangle is: $area")
  }

  def calculateArea(l: Int, b: Int): Int = {
    l * b
  }
}
