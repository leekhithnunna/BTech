class BankAccount(val accountNumber: String, private var balance: BigDecimal) {
  require(accountNumber != null && accountNumber.nonEmpty, "accountNumber cannot be empty.")
  require(balance >= 0, "Initial balance cannot be negative.")

  def getBalance: BigDecimal = balance

  def deposit(amount: BigDecimal): BigDecimal = {
    require(amount != null && amount > 0, "Deposit amount must be positive.")
    balance += amount
    balance
  }

  def withdraw(amount: BigDecimal): BigDecimal = {
    require(amount != null && amount > 0, "Withdrawal amount must be positive.")
    require(amount <= balance, "Insufficient funds for withdrawal.")
    balance -= amount
    balance
  }

  override def toString: String =
    s"BankAccount(accountNumber=$accountNumber, balance=$balance)"
}

object BankAccountDemo {
  def main(args: Array[String]): Unit = {
    val acc = new BankAccount("ACC-1001", BigDecimal(1000))
    println(acc)
    println(s"After deposit: ${acc.deposit(BigDecimal(250))}")
    println(s"After withdraw: ${acc.withdraw(BigDecimal(300))}")
    println(acc)
  }
}

