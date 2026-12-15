error id: file:///C:/Users/leekh/Downloads/CODING/Scala_codes/trail.scala:[805..806) in Input.VirtualFile("file:///C:/Users/leekh/Downloads/CODING/Scala_codes/trail.scala", "class trail (val companyName: String, val modelName: String, var price: Double, val storage: Int) {

  def get_details(): Unit = {
    println(s"Company Name: $companyName")
    println(s"Model Name: $modelName")
    println(f"Price: Rs. $price%.2f")
    println(s"Storage: $storage GB")
  }

  def display_details(): Unit = {
    println("After applying discount (if applicable):")
    println(s"Company Name: $companyName")
    println(s"Model Name: $modelName")
    println(f"Discounted Price: Rs. $price%.2f")
    println(s"Storage: $storage GB")
  }

  def discount(): Unit = {
    if (price > 10000) {
      println(s"Applying 5% discount on $modelName")
      price = price * 0.95
    } else {
      println(s"No discount applicable for $modelName")
    }
  }
}

object  {
  def main(args: Array[String]): Unit = {

    val phones = Array(
      new MobilePhone("Apple", "iPhone 14", 120000, 1000),
      new MobilePhone("Redmi", "realme GT 2", 35000, 128),
      new MobilePhone("Google", "Pixel 7", 10500, 256)
    )

    for (phone <- phones) {
      println("Original Details:")
      phone.get_details()
      phone.discount()
      println("Updated Details:")
      phone.display_details()
      println("---------")
    }
  }
}
")
file:///C:/Users/leekh/Downloads/CODING/Scala_codes/trail.scala
file:///C:/Users/leekh/Downloads/CODING/Scala_codes/trail.scala:28: error: expected identifier; obtained lbrace
object  {
        ^
#### Short summary: 

expected identifier; obtained lbrace