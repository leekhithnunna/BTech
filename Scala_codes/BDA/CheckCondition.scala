object CheckCondition {
  def main(args: Array[String]): Unit = {
    val a = 1
    val b = 2

    if(a == 22 || b == 22 || (a + b == 3))
      println(true)
    else
      println(false)
  }
}
