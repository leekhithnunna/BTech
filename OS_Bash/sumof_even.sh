read -p "Enter a number: " num

sum=0
for (( i=2; i<=num; i+=2 )); do
    sum=$((sum + i))
done

echo "The sum of even numbers up to $num is $sum"
