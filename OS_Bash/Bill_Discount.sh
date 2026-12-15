echo "Enter total bill amount:"
read n

if [ $n -lt 100 ]; then
    discount=`expr $n \* 2 / 100`
    echo "Discount amount: $discount"
elif [ $n -lt 500 ]; then
    discount=`expr $n \* 5 / 100`
    echo "Discount amount: $discount"
else
    discount=`expr $n \* 10 / 100`
    echo "Discount amount: $discount"
fi

grandtotal=`expr $n - $discount`
echo "Grand Total Bill: $grandtotal"

exit 0
