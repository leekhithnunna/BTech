object SetOperations {
  def main(args: Array[String]): Unit = {
    // 1. Create two sets
    val set1 = Set(1, 2, 3, 4, 5)
    val set2 = Set(4, 5, 6, 7, 8)

    println(s"Set 1: $set1")
    println(s"Set 2: $set2")

    // 2. Find the intersection (common elements)
    // You can use either the 'intersect' method or the '&' symbol
    val intersection = set1.intersect(set2)
    val intersectionSymbolic = set1 & set2

    println(s"\nIntersection (common elements): $intersection")
    println(s"Intersection (symbolic): $intersectionSymbolic")

    // 3. Find the difference (elements in set1 but not in set2)
    // You can use either the 'diff' method or the '&~' symbol
    val difference = set1.diff(set2)
    val differenceSymbolic = set1 &~ set2

    println(s"Difference (set1 - set2): $difference")
    println(s"Difference (symbolic): $differenceSymbolic")

    // Difference (elements in set2 but not in set1)
    val differenceReverse = set2.diff(set1)
    println(s"Difference (set2 - set1): $differenceReverse")
  }
}

