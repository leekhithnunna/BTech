object RemoveArray {
  def main(args: Array[String]): Unit = {
    val colors = Array("Red","Blue","Green")

    colors(0) = ""   // remove by replacing
    println(colors.mkString(", "))
  }
}
