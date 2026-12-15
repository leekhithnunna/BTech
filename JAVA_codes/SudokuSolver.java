import javax.swing.*;
import java.awt.*;
import java.awt.event.*;

public class SudokuSolver extends JFrame implements ActionListener {
    private static final int N = 9;
    private final JTextField[][] grid;

    public SudokuSolver() {
        setTitle("Sudoku Solver");
        setSize(500, 500);
        setDefaultCloseOperation(EXIT_ON_CLOSE);

        grid = new JTextField[N][N];
        JPanel panel = new JPanel();
        panel.setLayout(new GridLayout(N, N));

        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                grid[i][j] = new JTextField();
                panel.add(grid[i][j]);
            }
        }

        JButton solveButton = new JButton("Solve");
        solveButton.addActionListener(this);

        add(panel, BorderLayout.CENTER);
        add(solveButton, BorderLayout.SOUTH);
        setVisible(true);
    }

    public void solveSudoku() {
        int[][] board = new int[N][N];
        // Get input from the grid
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                String text = grid[i][j].getText();
                board[i][j] = text.isEmpty() ? 0 : Integer.parseInt(text);
            }
        }
        if (solve(board)) {
            // Update the grid with solved values
            for (int i = 0; i < N; i++) {
                for (int j = 0; j < N; j++) {
                    grid[i][j].setText(Integer.toString(board[i][j]));
                }
            }
        } else {
            JOptionPane.showMessageDialog(this, "No solution exists for the given Sudoku puzzle.", "Sudoku Solver", JOptionPane.ERROR_MESSAGE);
        }
    }

    public boolean solve(int[][] board) {
        int row = -1;
        int col = -1;
        boolean isEmpty = true;

        // Find the first empty cell
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                if (board[i][j] == 0) {
                    row = i;
                    col = j;
                    isEmpty = false;
                    break;
                }
            }
            if (!isEmpty) {
                break;
            }
        }

        // If no empty cell found, the puzzle is solved
        if (isEmpty) {
            return true;
        }

        // Try filling the empty cell with numbers 1 to 9
        for (int num = 1; num <= N; num++) {
            if (isSafe(board, row, col, num)) {
                board[row][col] = num;
                if (solve(board)) {
                    return true; // Found a solution
                } else {
                    board[row][col] = 0; // Backtrack
                }
            }
        }

        return false; // No solution found
    }

    public boolean isSafe(int[][] board, int row, int col, int num) {
        // Check if num is not already in current row, col, and 3x3 subgrid
        for (int x = 0; x < N; x++) {
            if (board[row][x] == num || board[x][col] == num || board[row - row % 3 + x / 3][col - col % 3 + x % 3] == num) {
                return false;
            }
        }
        return true;
    }

    @Override
    public void actionPerformed(ActionEvent e) {
        solveSudoku();
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(SudokuSolver::new);
    }
}
