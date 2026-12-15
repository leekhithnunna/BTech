class Triangle(val side1: Double, val side2: Double, val side3: Double) {
  require(side1 > 0 && side2 > 0 && side3 > 0, "Sides must be positive.")

  private def isValidTriangle: Boolean =
    side1 + side2 > side3 && side1 + side3 > side2 && side2 + side3 > side1

  // Checks whether the triangle is equilateral.
  def isEquilateral: Boolean =
    isValidTriangle && side1 == side2 && side2 == side3

  override def toString: String =
    s"Triangle(side1=$side1, side2=$side2, side3=$side3)"
}

object TriangleDemo {
  def main(args: Array[String]): Unit = {
    val t1 = new Triangle(3, 3, 3)
    val t2 = new Triangle(3, 4, 5)
    println(s"$t1 is equilateral? ${t1.isEquilateral}")
    println(s"$t2 is equilateral? ${t2.isEquilateral}")
  }
}

