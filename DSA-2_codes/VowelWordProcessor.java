import java.util.Stack;

public class VowelWordProcessor {

    private static boolean startsWithVowel(String word) {
        char firstChar = Character.toLowerCase(word.charAt(0));
        return firstChar == 'a' || firstChar == 'e' || firstChar == 'i' || firstChar == 'o' || firstChar == 'u';
    }

    public static void processSentence(String sentence) {
        Stack<String> stack = new Stack<>();
        String[] words = sentence.split(" ");

        for (String word : words) {
            if (startsWithVowel(word)) {

                int count = 0;
                while (!stack.isEmpty() && count < 3) {
                    System.out.print(stack.pop() + " ");
                    count++;
                }
            } else {

                stack.push(word);
            }
        }

        while (!stack.isEmpty()) {
            System.out.print(stack.pop() + " ");
        }
    }

    public static void main(String[] args) {
        String sentence = "The quick brown fox jumps over the flying eagle";
        System.out.println("Processed output:");
        processSentence(sentence);
    }
}
