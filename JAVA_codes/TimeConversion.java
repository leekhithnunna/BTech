import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;
import java.util.TimeZone;

public class TimeConversion extends JFrame implements ActionListener {
    private JLabel selectCountryLabel, localTimeLabel, countryTimeLabel;
    private JComboBox<String> countrySelector;
    private JButton convertButton;
    private JPanel panel;

    public TimeConversion() {
        setTitle("Time Conversion by Country");
        setSize(400, 200);
        setDefaultCloseOperation(EXIT_ON_CLOSE);

        panel = new JPanel();
        panel.setLayout(new GridLayout(4, 2));

        selectCountryLabel = new JLabel("Select Country:");
        localTimeLabel = new JLabel("Local Time:");
        countryTimeLabel = new JLabel("Country Time:");

        String[] countryOptions = TimeZone.getAvailableIDs();
        countrySelector = new JComboBox<>(countryOptions);

        convertButton = new JButton("Convert");
        convertButton.addActionListener(this);

        panel.add(selectCountryLabel);
        panel.add(countrySelector);
        panel.add(localTimeLabel);
        panel.add(new JLabel(getLocalTime()));
        panel.add(new JLabel()); // Empty label placeholder
        panel.add(convertButton);
        panel.add(countryTimeLabel);
        panel.add(new JLabel()); // Empty label placeholder

        add(panel);
        setVisible(true);
    }

    public String getLocalTime() {
        LocalDateTime now = LocalDateTime.now();
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
        return now.format(formatter);
    }

    public String getCountryTime(String selectedCountry) {
        LocalDateTime now = LocalDateTime.now(ZoneId.of(selectedCountry));
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
        return now.format(formatter);
    }

    public void actionPerformed(ActionEvent e) {
        String selectedCountry = (String) countrySelector.getSelectedItem();
        String countryTime = getCountryTime(selectedCountry);
        countryTimeLabel.setText("Country Time: " + countryTime);
    }

    public static void main(String[] args) {
        new TimeConversion();
    }
}
