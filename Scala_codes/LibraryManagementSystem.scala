class Book(val id: Int, val title: String, var isAvailable: Boolean)

object LibraryManagementSystem {

  private var books: List[Book] = List(
    new Book(1, "The Great Gatsby", true),
    new Book(2, "1984", true),
    new Book(3, "To Kill a Mockingbird", true),
    new Book(4, "Pride and Prejudice", true)
  )

  def main(args: Array[String]): Unit = {
    println("Welcome to the Library")

    displayAvailableBooks()

    checkOutBook(1)

    checkOutBook(1)

    returnBook(1)

    displayAvailableBooks()
  }

  def displayAvailableBooks(): Unit = {
    println("\nAvailable Books:")
    books.filter(_.isAvailable).foreach(book => println(s"ID: ${book.id}, Title: ${book.title}"))
  }

  def checkOutBook(bookId: Int): Unit = {
    val bookOption = books.find(book => book.id == bookId && book.isAvailable)
    bookOption match {
      case Some(book) =>
        book.isAvailable = false
        println(s"\nYou have checked out: '${book.title}'")
      case None =>
        println(s"\nBook with ID $bookId is either not available or already checked out.")
    }
  }

  def returnBook(bookId: Int): Unit = {
    val bookOption = books.find(book => book.id == bookId && !book.isAvailable)
    bookOption match {
      case Some(book) =>
        book.isAvailable = true
        println(s"\nYou have returned: '${book.title}'")
      case None =>
        println(s"\nBook with ID $bookId is not checked out or does not exist.")
    }
  }
}
