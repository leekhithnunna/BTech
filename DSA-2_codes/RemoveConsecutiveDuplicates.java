import java.util.Stack;

public class RemoveConsecutiveDuplicates {

    public static String removeDuplicates(String input) {
        Stack<Character> mainStack = new Stack<>();
        Stack<Character> tempStack = new Stack<>();

        for (char ch : input.toCharArray()) {

            if (mainStack.isEmpty() || mainStack.peek() != ch) {
                mainStack.push(ch);
            }
        }

        while (!mainStack.isEmpty()) {
            tempStack.push(mainStack.pop());
        }

        StringBuilder result = new StringBuilder();
        while (!tempStack.isEmpty()) {
            result.append(tempStack.pop());
        }

        return result.toString();
    }

    public static void main(String[] args) {
        String input = "bbbaccddaaa";
        String result = removeDuplicates(input);
        System.out.println("Original String: " + input);
        System.out.println("String after removing consecutive duplicates: " + result);
    }
}
