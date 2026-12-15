object SecondLargestElement {
  def main(args: Array[String]): Unit = {
    // 1. Create a Set of integers
    val nums = Set(10, 50, 30, 20, 40)

    // 2. Check if the set has at least two unique elements
    if (nums.size < 2) {
      println("The set must have at least two unique elements.")
    } else {
      // 3. Find the second largest element
      // Convert to list, sort in descending order, and pick the second element (index 1)
      val secondLargest = nums.toList.sorted(Ordering[Int].reverse)(1)

      // Output the results
      println(s"Original Set: $nums")
      println(s"Second largest element: $secondLargest")
    }
  }
}

