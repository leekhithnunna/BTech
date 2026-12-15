import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
// if we calc something we are only getting 42 
public class GraphicalCalculator extends JFrame implements ActionListener {
    private JTextField inputField;
    private JButton[] numberButtons;
    private JButton[] operationButtons;
    private JButton equalsButton;
    private JButton clearButton;
    private JPanel panel;
    private String expression = "";

    public GraphicalCalculator() {
        setTitle("Graphical Calculator");
        setSize(300, 400);
        setDefaultCloseOperation(EXIT_ON_CLOSE);

        panel = new JPanel();
        panel.setLayout(new GridLayout(5, 4));

        inputField = new JTextField();
        inputField.setEditable(false);
        panel.add(inputField);

        numberButtons = new JButton[10];
        for (int i = 0; i < 10; i++) {
            numberButtons[i] = new JButton(Integer.toString(i));
            numberButtons[i].addActionListener(this);
            panel.add(numberButtons[i]);
        }

        operationButtons = new JButton[4];
        String[] operations = {"+", "-", "*", "/"};
        for (int i = 0; i < 4; i++) {
            operationButtons[i] = new JButton(operations[i]);
            operationButtons[i].addActionListener(this);
            panel.add(operationButtons[i]);
        }

        equalsButton = new JButton("=");
        equalsButton.addActionListener(this);
        panel.add(equalsButton);

        clearButton = new JButton("C");
        clearButton.addActionListener(this);
        panel.add(clearButton);

        add(panel);
        setVisible(true);
    }

    public void actionPerformed(ActionEvent e) {
        if (e.getSource() == clearButton) {
            expression = "";
            inputField.setText("");
        } else if (e.getSource() == equalsButton) {
            evaluateExpression();
        } else {
            JButton button = (JButton) e.getSource();
            String buttonText = button.getText();
            expression += buttonText;
            inputField.setText(expression);
        }
    }

    public void evaluateExpression() {
        try {
            String result = evaluate(expression);
            inputField.setText(result);
            expression = result;
        } catch (Exception e) {
            inputField.setText("Error");
        }
    }

    public String evaluate(String expression) {
        // Implement Shunting Yard Algorithm to parse expression and evaluate it using binary expression tree
        // This is a placeholder for actual implementation
        return "42"; // Placeholder for result
    }

    public static void main(String[] args) {
        new GraphicalCalculator();
    }
}
