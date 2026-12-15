public class TwoStacksArray   
{  
int s;  
int t1, t2;  
// array that will be used for storing    
// the elements of the two stacks  
int a[];  
// Constructor of the class  
TwoStacksArray(int size)  
{  
// allocating the memory for the two stacks  
a = new int[size];  
this.s = size;  
t1 = -1;  
t2 = size;  
}  
// a method for pushing an element i into the stack 1  
void push1(int i)  
{  
// There is at least one vacant space for  
// the new element  
if (t1 < t2 - 1)   
{  
t1 = t1 + 1;  
a[t1] = i;  
}  
else   
{  
System.out.println("Overflow of the Stack");  
System.exit(1);  
}  
}  
// Method for pushing an element j into the stack 2  
void push2(int i)  
{  
// There is at least one vacant space for  
// the new element  
if (t1 < t2 - 1)   
{  
t2 = t2 - 1;  
a[t2] = i;  
}  
else   
{  
System.out.println("Overflow of the Stack");  
System.exit(1);  
}  
}  
// Method for popping an element from the first stack  
int pop1()  
{  
if (t1 >= 0)   
{  
int i = a[t1];  
t1 = t1 - 1;  
return i;  
}  
else   
{  
System.out.println("Overflow of the Stack");  
System.exit(1);  
}  
return 0;  
}  
// Method to pop an element from the second stack  
int pop2()  
{  
if (t2 < s)   
{  
int i = a[t2];  
t2 = t2 + 1;  
return i;  
}  
else   
{  
System.out.println("Overflow of the Stack");  
System.exit(1);  
}  
return 0;  
}  
// main method  
public static void main(String argvs[])  
{
TwoStacksArray ts = new TwoStacksArray(5);  
ts.push1(50);  
ts.push2(101);  
ts.push2(150);  
ts.push1(191);  
ts.push2(17);  
System.out.println("The popped element from the stack 1 is: " + ts.pop1());  
// as one element from the stack 1 is popped  
// space for the one element is empty  
ts.push2(40);  
System.out.println("The popped element from the stack 2 is: " + ts.pop2());  
}  
}  