case class ContactInfo(name: String, email: String, address: String)

class Customer(val contactInfo: ContactInfo) {
  override def toString: String = s"Customer(contactInfo=$contactInfo)"
}

object CustomerDemo {
  def main(args: Array[String]): Unit = {
    val ci = ContactInfo(
      name = "Alice",
      email = "alice@example.com",
      address = "12 Main Street, Springfield"
    )

    val customer = new Customer(ci)
    println(customer)
    println(s"Customer name: ${customer.contactInfo.name}")
  }
}

