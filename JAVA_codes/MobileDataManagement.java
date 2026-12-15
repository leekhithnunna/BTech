import javax.swing.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.HashMap;
import java.util.Map;

public class MobileDataManagement extends JFrame {
    private JTextField phoneNumberField;
    private JTextField dataField;
    private JButton addButton;
    private JTextArea displayArea;

    private Map<String, Integer> mobileDataMap;

    public MobileDataManagement() {
        setTitle("Mobile Data Management");
        setSize(400, 300);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        JPanel panel = new JPanel();
        phoneNumberField = new JTextField(10);
        dataField = new JTextField(10);
        addButton = new JButton("Add");
        displayArea = new JTextArea(10, 30);

        mobileDataMap = new HashMap<>();

        addButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                addMobileData();
            }
        });

        panel.add(new JLabel("Phone Number:"));
        panel.add(phoneNumberField);
        panel.add(new JLabel("Data Used:"));
        panel.add(dataField);
        panel.add(addButton);
        panel.add(displayArea);

        add(panel);
        setVisible(true);
    }

    private void addMobileData() {
        String phoneNumber = phoneNumberField.getText();
        int dataUsed = Integer.parseInt(dataField.getText());

        if (mobileDataMap.containsKey(phoneNumber)) {
            int existingData = mobileDataMap.get(phoneNumber);
            mobileDataMap.put(phoneNumber, existingData + dataUsed);
        } else {
            mobileDataMap.put(phoneNumber, dataUsed);
        }

        displayMobileData();
    }

    private void displayMobileData() {
        StringBuilder sb = new StringBuilder();
        sb.append("Phone Number\tData Used\n");
        for (Map.Entry<String, Integer> entry : mobileDataMap.entrySet()) {
            sb.append(entry.getKey()).append("\t\t\t").append(entry.getValue()).append("\n");
        }
        displayArea.setText(sb.toString());
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(new Runnable() {
            @Override
            public void run() {
                new MobileDataManagement();
            }
        });
    }
}
