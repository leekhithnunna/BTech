/* 1.	Define a class named Mobile phone  with data members company name, model name, price and storage. Define  the following methods
a.	get_details
b.	display_details : (to be called after the discount has been applied)
c.	discount : the method discount will provide a 5% discount if the price is above 10000. 
          Illustrate the concept of creating an array of objects.
 */

class MobilePhone(val companyName: String, val modelName: String, var price: Double, val storage: Int) {

  def get_details(): Unit = {
    println(s"$companyName $modelName $price $storage")
  }

  def display_details(): Unit = {
    println(s"$companyName $modelName ${price}%.2f $storage")
  }

  def discount(): Unit = {
    if (price > 10000) {
      price = price * 0.95
    }
  }
}

object TestMobilePhone {
  def main(args: Array[String]): Unit = {

    val phones = Array(
      new MobilePhone("Apple", "iPhone 14", 120000, 1000),
      new MobilePhone("Redmi", "realme GT 2", 35000, 128),
      new MobilePhone("Google", "Pixel 7", 10500, 256)
    )

    for (phone <- phones) {
      phone.get_details()
      phone.discount()
      phone.display_details()
      println("---------")
    }
  }
}
