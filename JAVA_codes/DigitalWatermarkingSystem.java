import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.io.File;
import java.io.IOException;
import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;

public class DigitalWatermarkingSystem {
    private JFrame frame;
    private JPanel loginPanel, registerPanel, userPanel;
    private JTextField usernameField, registerUsernameField;
    private JPasswordField passwordField, registerPasswordField;
    private JButton loginButton, registerButton, uploadButton, processButton;
    private JLabel statusLabel, watermarkLabel;
    private JTextArea watermarkTextArea;
    private BufferedImage originalImage, watermarkedImage;

    public DigitalWatermarkingSystem() {
        frame = new JFrame("Digital Watermarking System");
        frame.setSize(400, 300);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);

        loginPanel = new JPanel();
        loginPanel.setLayout(new GridLayout(3, 2));
        JLabel usernameLabel = new JLabel("Username:");
        usernameField = new JTextField();
        JLabel passwordLabel = new JLabel("Password:");
        passwordField = new JPasswordField();
        loginButton = new JButton("Login");
        loginButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                // Handle login
                String username = usernameField.getText();
                String password = new String(passwordField.getPassword());
                // Validate credentials
                // If valid, show user panel
                // Else, show error message
            }
        });
        loginPanel.add(usernameLabel);
        loginPanel.add(usernameField);
        loginPanel.add(passwordLabel);
        loginPanel.add(passwordField);
        loginPanel.add(new JLabel());
        loginPanel.add(loginButton);

        registerPanel = new JPanel();
        registerPanel.setLayout(new GridLayout(3, 2));
        JLabel registerUsernameLabel = new JLabel("Username:");
        registerUsernameField = new JTextField();
        JLabel registerPasswordLabel = new JLabel("Password:");
        registerPasswordField = new JPasswordField();
        registerButton = new JButton("Register");
        registerButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                // Handle registration
                String username = registerUsernameField.getText();
                String password = new String(registerPasswordField.getPassword());
                // Add user to database
                // Show success message
            }
        });
        registerPanel.add(registerUsernameLabel);
        registerPanel.add(registerUsernameField);
        registerPanel.add(registerPasswordLabel);
        registerPanel.add(registerPasswordField);
        registerPanel.add(new JLabel());
        registerPanel.add(registerButton);

        userPanel = new JPanel();
        userPanel.setLayout(new GridLayout(4, 1));
        uploadButton = new JButton("Upload Image");
        uploadButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                // Handle image upload
                JFileChooser fileChooser = new JFileChooser();
                int returnValue = fileChooser.showOpenDialog(null);
                if (returnValue == JFileChooser.APPROVE_OPTION) {
                    File selectedFile = fileChooser.getSelectedFile();
                    try {
                        originalImage = ImageIO.read(selectedFile);
                        // Display original image
                    } catch (IOException ex) {
                        ex.printStackTrace();
                    }
                }
            }
        });
        watermarkLabel = new JLabel("Enter Watermark Text:");
        watermarkTextArea = new JTextArea();
        processButton = new JButton("Process Image");
        processButton.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {
                // Handle watermarking
                String watermarkText = watermarkTextArea.getText();
                // Watermark original image
                // Display watermarked image
            }
        });
        userPanel.add(uploadButton);
        userPanel.add(watermarkLabel);
        userPanel.add(watermarkTextArea);
        userPanel.add(processButton);

        statusLabel = new JLabel();

        frame.add(loginPanel, BorderLayout.CENTER);
        frame.add(statusLabel, BorderLayout.SOUTH);
        frame.setVisible(true);
    }

    public static void main(String[] args) {
        new DigitalWatermarkingSystem();
    }
}
