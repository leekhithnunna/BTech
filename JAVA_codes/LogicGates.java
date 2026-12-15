import javax.swing.*;
import java.awt.*;
import java.awt.event.*;

public class LogicGates extends JFrame implements ActionListener {
    private JLabel inputLabel1, inputLabel2, inputLabel3, outputLabel;
    private JTextField inputField1, inputField2, inputField3;
    private JComboBox<String> gateSelector;
    private JButton calculateButton;
    private JPanel panel;

    public LogicGates() {
        setTitle("Logic Gates");
        setSize(400, 200);
        setDefaultCloseOperation(EXIT_ON_CLOSE);

        panel = new JPanel();
        panel.setLayout(new GridLayout(5, 2));

        inputLabel1 = new JLabel("Input 1:");
        inputLabel2 = new JLabel("Input 2:");
        inputLabel3 = new JLabel("Input 3:");
        outputLabel = new JLabel("Result:");

        inputField1 = new JTextField();
        inputField2 = new JTextField();
        inputField3 = new JTextField();

        String[] gateOptions = { "AND", "OR", "NOT", "NAND", "NOR" };
        gateSelector = new JComboBox<>(gateOptions);

        calculateButton = new JButton("Calculate");
        calculateButton.addActionListener(this);

        panel.add(inputLabel1);
        panel.add(inputField1);
        panel.add(inputLabel2);
        panel.add(inputField2);
        panel.add(inputLabel3);
        panel.add(inputField3);
        panel.add(new JLabel("Select Gate:"));
        panel.add(gateSelector);
        panel.add(calculateButton);
        panel.add(outputLabel);

        add(panel);
        setVisible(true);
    }

    public void actionPerformed(ActionEvent e) {
        int input1 = Integer.parseInt(inputField1.getText());
        int input2 = Integer.parseInt(inputField2.getText());
        int input3 = Integer.parseInt(inputField3.getText());

        String selectedGate = (String) gateSelector.getSelectedItem();
        int result = 0;

        switch (selectedGate) {
            case "AND":
                result = input1 & input2 & input3;
                break;
            case "OR":
                result = input1 | input2 | input3;
                break;
            case "NOT":
                result = input1 == 0 ? 1 : 0;
                break;
            case "NAND":
                result = ~(input1 & input2 & input3);
                break;
            case "NOR":
                result = ~(input1 | input2 | input3);
                break;
        }

        outputLabel.setText("Result: " + result);
    }

    public static void main(String[] args) {
        new LogicGates();
    }
}
