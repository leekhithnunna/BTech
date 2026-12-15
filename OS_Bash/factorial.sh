read -p "Enter a number: " num

fact=1

if [ "$num" -eq 0 ]; then
    echo "Factorial is 1"
else
    for (( i=1; i<=num; i++ ))
    do
        fact=$((fact * i))
    done
    echo "Factorial is $fact"
fi
