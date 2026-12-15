/* 2.	A class named “Shape” has data members no_of_sides and methods calculate_area() and find_perimeter(). Two classes namely “Circle” and “Rectangle” are inherited from Shape class. Class Circle has a data member radius and Class Rectangle has data members -width and height. Illustrate the following concepts of creating objects and method overloading and constructor overloading. */

class Shape(val no_of_sides: Int) {

  def calculate_area(): Double = {
    println("Area calculation not implemented")
    0.0
  }

  def find_perimeter(): Double = {
    println("Perimeter calculation not implemented")
    0.0
  }
}

class Circle(radius: Double) extends Shape(1) {

  def this() = {
    this(1.0)  
  }

  override def calculate_area(): Double = {
    math.Pi * radius * radius
  }

  override def find_perimeter(): Double = {
    2 * math.Pi * radius
  }
}

class Rectangle(width: Double, height: Double) extends Shape(4) {

  def this(side: Double) = {
    this(side, side)  
  }

  override def calculate_area(): Double = {
    width * height
  }

  override def find_perimeter(): Double = {
    2 * (width + height)
  }
}

object TestShapes {
  def main(args: Array[String]): Unit = {

    val circle1 = new Circle()
    println(s"Circle (radius: 1.0): Area = ${circle1.calculate_area()}, Perimeter = ${circle1.find_perimeter()}")

    val circle2 = new Circle(5.0)
    println(s"Circle (radius: 5.0): Area = ${circle2.calculate_area()}, Perimeter = ${circle2.find_perimeter()}")

    val square = new Rectangle(4.0) 
    println(s"Square (side: 4.0): Area = ${square.calculate_area()}, Perimeter = ${square.find_perimeter()}")

    val rectangle = new Rectangle(3.0, 6.0)
    println(s"Rectangle (width: 3.0, height: 6.0): Area = ${rectangle.calculate_area()}, Perimeter = ${rectangle.find_perimeter()}")
  }
}
