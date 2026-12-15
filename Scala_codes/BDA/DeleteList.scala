object DeleteList {
  def main(args: Array[String]): Unit = {
    val nums = List(1,3,5,7)

    val newList = nums.filter(_ != 3)
    println(newList)
  }
}
