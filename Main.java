package crudcontactos;

import javax.swing.SwingUtilities;

public class Main {
    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            ContactGUI gui = new ContactGUI();
            gui.setVisible(true);
        });
    }
}