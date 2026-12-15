object AvgArray {
  def main(args: Array[String]): Unit = {
    val nums = Array(1,2,3,4,5)

    var total = 0.0
    for(i <- nums){
      total += i
    }

    println("Average = " + total/nums.length)
  }
}
