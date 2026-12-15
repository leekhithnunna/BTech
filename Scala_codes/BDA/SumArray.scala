object SumArray {
  def main(args: Array[String]): Unit = {
    val nums = Array(1.2, 1.7, 1.12, 1.16)

    val sum1 = nums.sum
    println("Using sum(): " + sum1)

    var total = 0.0
    for(i <- 0 until nums.length){
      total += nums(i)
    }

    println("Using loop: " + total)
  }
}
