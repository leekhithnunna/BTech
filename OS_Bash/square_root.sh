read -p "Enter a number: " number

if [ $number -lt 0 ]; then
    echo "Square root of negative numbers is not defined."
else
    sqrt=0
    while [ $((sqrt * sqrt)) -le $number ]; do
        sqrt=$((sqrt + 1))
    done
    sqrt=$((sqrt - 1))
    echo "Square root of $number is approximately $sqrt"
fi
