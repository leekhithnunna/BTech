echo "Enter the time 1 hour (HH): "
read HH1
echo "Enter the time 1 min (MM): "
read MM1
echo "Enter the time 1 second (SS): "
read SS1

echo "Enter the time 2 hour (HH): "
read HH2
echo "Enter the time 2 min (MM): "
read MM2
echo "Enter the time 2 second (SS): "
read SS2

Seconds1=$(expr $HH1 \* 3600 + $MM1 \* 60 + $SS1)
Seconds2=$(expr $HH2 \* 3600 + $MM2 \* 60 + $SS2)
echo "The time 1 is $Seconds1 seconds"
echo "The time 2 is $Seconds2 seconds"
echo " "

if [ $Seconds1 -gt $Seconds2 ]; then
    diff=$(expr $Seconds1 - $Seconds2)
elif [ $Seconds2 -gt $Seconds1 ]; then
    diff=$(expr $Seconds2 - $Seconds1)
elif [ $Seconds1 -eq $Seconds2 ]; then
    diff=0
fi    

echo "The time difference in seconds is $diff"