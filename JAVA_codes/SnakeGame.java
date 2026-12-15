import java.awt.event.KeyEvent;
import java.awt.event.KeyListener;
import javax.swing.*;
import java.awt.*;
import java.util.ArrayList;
import java.util.Random;

public class SnakeGame extends JPanel implements KeyListener {

    private final int WIDTH = 500;
    private final int HEIGHT = 500;
    private final int FOOD_SIZE = 10;
    private final int DELAY = 100;

    private ArrayList<int[]> snake;
    private String snakeDirection;
    private int[] foodPos;
    private Timer timer;

    public SnakeGame() {
        setPreferredSize(new Dimension(WIDTH, HEIGHT));
        setBackground(Color.BLACK);
        setFocusable(true);
        addKeyListener(this);

        snake = new ArrayList<>();
        snake.add(new int[]{0, 0});
        snakeDirection = "up";
        foodPos = getRandomFoodPos();

        timer = new Timer(DELAY, e -> moveSnake());
        timer.start();
    }

    private void moveSnake() {
        int[] newHead = snake.get(snake.size() - 1).clone();
        newHead[0] += switch (snakeDirection) {
            case "up" -> 0;
            case "down" -> 0;
            case "left" -> -20;
            case "right" -> 20;
            default -> throw new IllegalStateException("Unexpected value: " + snakeDirection);
        };
        newHead[1] += switch (snakeDirection) {
            case "up" -> -20;
            case "down" -> 20;
            case "left" -> 0;
            case "right" -> 0;
            default -> throw new IllegalStateException("Unexpected value: " + snakeDirection);
        };

        if (newHead[0] > WIDTH / 2)
            newHead[0] -= WIDTH;
        else if (newHead[0] < -WIDTH / 2)
            newHead[0] += WIDTH;
        else if (newHead[1] > HEIGHT / 2)
            newHead[1] -= HEIGHT;
        else if (newHead[1] < -HEIGHT / 2)
            newHead[1] += HEIGHT;

        if (snakeCollision(newHead)) {
            reset();
        } else {
            snake.add(newHead);
            if (!foodCollision()) {
                snake.remove(0);
            }
        }

        repaint();
    }

    private boolean snakeCollision(int[] head) {
        return snake.subList(0, snake.size() - 1).contains(head);
    }

    private boolean foodCollision() {
        int[] head = snake.get(snake.size() - 1);
        return head[0] == foodPos[0] && head[1] == foodPos[1];
    }

    private void reset() {
        snake.clear();
        snake.add(new int[]{0, 0});
        snakeDirection = "up";
        foodPos = getRandomFoodPos();
    }

    private int[] getRandomFoodPos() {
        Random random = new Random();
        int x = random.nextInt(WIDTH / 20) * 20 - WIDTH / 2 + FOOD_SIZE;
        int y = random.nextInt(HEIGHT / 20) * 20 - HEIGHT / 2 + FOOD_SIZE;
        return new int[]{x, y};
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);
        // Draw snake
        g.setColor(Color.YELLOW);
        for (int[] segment : snake) {
            g.fillRect(segment[0], segment[1], 20, 20);
        }

        // Draw food
        g.setColor(Color.RED);
        g.fillOval(foodPos[0], foodPos[1], FOOD_SIZE, FOOD_SIZE);
    }

    @Override
    public void keyPressed(KeyEvent e) {
        int key = e.getKeyCode();
        if (key == KeyEvent.VK_UP && !snakeDirection.equals("down")) {
            snakeDirection = "up";
        } else if (key == KeyEvent.VK_DOWN && !snakeDirection.equals("up")) {
            snakeDirection = "down";
        } else if (key == KeyEvent.VK_LEFT && !snakeDirection.equals("right")) {
            snakeDirection = "left";
        } else if (key == KeyEvent.VK_RIGHT && !snakeDirection.equals("left")) {
            snakeDirection = "right";
        }
    }

    @Override
    public void keyTyped(KeyEvent e) {
    }

    @Override
    public void keyReleased(KeyEvent e) {
    }

    public static void main(String[] args) {
        JFrame frame = new JFrame("Snake Game");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setResizable(false);
        frame.add(new SnakeGame());
        frame.pack();
        frame.setLocationRelativeTo(null);
        frame.setVisible(true);
    }
}
