package crudcontactos;

import javax.swing.*;
import java.awt.*;
import java.util.List;

public class ContactGUI extends JFrame {
    private JTextField txtName;
    private JTextField txtNumber;
    private JTextArea txtAreaDisplay;
    private JButton btnCreate, btnRead, btnUpdate, btnDelete, btnClear;
    private ContactManager manager;

    public ContactGUI() {
        manager = new ContactManager();
        initComponents();
    }

    private void initComponents() {
        setTitle("Gestión de Contactos - CRUD (Actividad 6)");
        setSize(520, 420);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);
        setLayout(new BorderLayout(10, 10));

        // Panel superior: Formulario de entrada
        JPanel formPanel = new JPanel(new GridLayout(2, 2, 10, 10));
        formPanel.setBorder(BorderFactory.createEmptyBorder(15, 15, 5, 15));

        formPanel.add(new JLabel("Nombre del Contacto:"));
        txtName = new JTextField();
        formPanel.add(txtName);

        formPanel.add(new JLabel("Número de Teléfono:"));
        txtNumber = new JTextField();
        formPanel.add(txtNumber);

        // Panel de botones CRUD
        JPanel buttonPanel = new JPanel(new FlowLayout(FlowLayout.CENTER, 10, 10));
        btnCreate = new JButton("Create");
        btnRead = new JButton("Read");
        btnUpdate = new JButton("Update");
        btnDelete = new JButton("Delete");
        btnClear = new JButton("Limpiar");

        buttonPanel.add(btnCreate);
        buttonPanel.add(btnRead);
        buttonPanel.add(btnUpdate);
        buttonPanel.add(btnDelete);
        buttonPanel.add(btnClear);

        JPanel topPanel = new JPanel(new BorderLayout());
        topPanel.add(formPanel, BorderLayout.NORTH);
        topPanel.add(buttonPanel, BorderLayout.CENTER);
        add(topPanel, BorderLayout.NORTH);

        // Panel central: Área de texto para mostrar resultados
        txtAreaDisplay = new JTextArea();
        txtAreaDisplay.setEditable(false);
        txtAreaDisplay.setFont(new Font("Monospaced", Font.PLAIN, 13));
        JScrollPane scrollPane = new JScrollPane(txtAreaDisplay);
        scrollPane.setBorder(BorderFactory.createTitledBorder("Lista de Contactos (friendsContact.txt)"));
        add(scrollPane, BorderLayout.CENTER);

        // Eventos de los botones
        btnCreate.addActionListener(e -> handleCreate());
        btnRead.addActionListener(e -> handleRead());
        btnUpdate.addActionListener(e -> handleUpdate());
        btnDelete.addActionListener(e -> handleDelete());
        btnClear.addActionListener(e -> clearFields());
    }

    private void handleCreate() {
        String name = txtName.getText().trim();
        String numberText = txtNumber.getText().trim();

        if (name.isEmpty() || numberText.isEmpty()) {
            JOptionPane.showMessageDialog(this, "Por favor, ingrese nombre y número.", "Campos vacíos", JOptionPane.WARNING_MESSAGE);
            return;
        }

        try {
            long number = Long.parseLong(numberText);
            String result = manager.createContact(name, number);
            JOptionPane.showMessageDialog(this, result);
            handleRead(); // Actualiza la vista automáticamente
        } catch (NumberFormatException ex) {
            JOptionPane.showMessageDialog(this, "El número debe ser un valor numérico válido.", "Error de formato", JOptionPane.ERROR_MESSAGE);
        }
    }

    private void handleRead() {
        List<Contact> contacts = manager.readContacts();
        txtAreaDisplay.setText("");
        if (contacts.isEmpty()) {
            txtAreaDisplay.setText("No hay contactos registrados en el archivo.");
        } else {
            for (Contact c : contacts) {
                txtAreaDisplay.append(c.toString() + "\n");
            }
        }
    }

    private void handleUpdate() {
        String name = txtName.getText().trim();
        String numberText = txtNumber.getText().trim();

        if (name.isEmpty() || numberText.isEmpty()) {
            JOptionPane.showMessageDialog(this, "Ingrese el nombre del contacto a actualizar y su nuevo número.", "Campos vacíos", JOptionPane.WARNING_MESSAGE);
            return;
        }

        try {
            long newNumber = Long.parseLong(numberText);
            String result = manager.updateContact(name, newNumber);
            JOptionPane.showMessageDialog(this, result);
            handleRead();
        } catch (NumberFormatException ex) {
            JOptionPane.showMessageDialog(this, "El nuevo número debe ser un valor numérico válido.", "Error de formato", JOptionPane.ERROR_MESSAGE);
        }
    }

    private void handleDelete() {
        String name = txtName.getText().trim();

        if (name.isEmpty()) {
            JOptionPane.showMessageDialog(this, "Ingrese el nombre del contacto que desea eliminar.", "Campo vacío", JOptionPane.WARNING_MESSAGE);
            return;
        }

        String result = manager.deleteContact(name);
        JOptionPane.showMessageDialog(this, result);
        handleRead();
    }

    private void clearFields() {
        txtName.setText("");
        txtNumber.setText("");
        txtName.requestFocus();
    }
}