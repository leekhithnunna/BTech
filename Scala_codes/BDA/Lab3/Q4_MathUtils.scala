object MathUtils {
  // Calculates factorial of n (n >= 0).
  def factorial(n: Int): BigInt = {
    require(n >= 0, "n must be non-negative.")

    @scala.annotation.tailrec
    def loop(i: Int, acc: BigInt): BigInt =
      if (i <= 1) acc else loop(i - 1, acc * i)

    loop(n, BigInt(1))
  }
}

object MathUtilsDemo {
  def main(args: Array[String]): Unit = {
    println(s"factorial(0) = ${MathUtils.factorial(0)}")
    println(s"factorial(5) = ${MathUtils.factorial(5)}")
  }
}

