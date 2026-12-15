read -p "Enter a number: " num

temp=$num
sum=0

while [ $num -gt 0 ]; do
    r=$((num % 10))
    sum=$((sum + r * r * r))
    num=$((num / 10))
done

if [ $sum -eq $temp ]; then
    echo "$temp is an Armstrong Number"
else
    echo "$temp is Not an Armstrong Number"
fi
