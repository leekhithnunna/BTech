echo "Enter the number 1"
read num1
echo "Enter the number 2"
read num2
echo " "
echo "Select the operation"
echo "1. Addition"
echo "2. Subtraction"
echo "3. Division"
echo "4. Multiplication"
echo " "
read operation

if [ $operation -eq 1 ]; then
    result=$(expr $num1 + $num2)
elif [ $operation -eq 2 ]; then
    result=$(expr $num1 - $num2)
elif [ $operation -eq 3 ]; then
    result=$(expr $num1 / $num2)
elif [ $operation -eq 4 ]; then
    result=$(expr $num1 \* $num2)
else
    echo "Invalid Input"
    exit 1
fi

echo "result = $result"
