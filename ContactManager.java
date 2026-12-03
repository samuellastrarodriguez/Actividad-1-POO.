package crudcontactos;

import java.io.File;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.util.ArrayList;
import java.util.List;

public class ContactManager {
    private static final String FILE_NAME = "friendsContact.txt";

    // CREATE
    public String createContact(String newName, long newNumber) {
        try {
            File file = new File(FILE_NAME);
            if (!file.exists()) {
                file.createNewFile();
            }

            try (RandomAccessFile raf = new RandomAccessFile(file, "rw")) {
                boolean found = false;
                while (raf.getFilePointer() < raf.length()) {
                    String line = raf.readLine();
                    if (line == null || line.trim().isEmpty()) continue;

                    String[] parts = line.split("!");
                    String name = parts[0];
                    long number = Long.parseLong(parts[1]);

                    if (name.equalsIgnoreCase(newName) || number == newNumber) {
                        found = true;
                        break;
                    }
                }

                if (!found) {
                    String contactRecord = newName + "!" + newNumber;
                    raf.writeBytes(contactRecord);
                    raf.writeBytes(System.lineSeparator());
                    return "Contacto agregado exitosamente.";
                } else {
                    return "Error: El nombre o el número ya existen.";
                }
            }
        } catch (IOException | NumberFormatException e) {
            return "Error al crear el contacto: " + e.getMessage();
        }
    }

    // READ
    public List<Contact> readContacts() {
        List<Contact> contacts = new ArrayList<>();
        try {
            File file = new File(FILE_NAME);
            if (!file.exists()) {
                file.createNewFile();
                return contacts;
            }

            try (RandomAccessFile raf = new RandomAccessFile(file, "r")) {
                while (raf.getFilePointer() < raf.length()) {
                    String line = raf.readLine();
                    if (line == null || line.trim().isEmpty()) continue;

                    String[] parts = line.split("!");
                    if (parts.length == 2) {
                        String name = parts[0];
                        long number = Long.parseLong(parts[1]);
                        contacts.add(new Contact(name, number));
                    }
                }
            }
        } catch (IOException | NumberFormatException e) {
            System.err.println("Error al leer los contactos: " + e.getMessage());
        }
        return contacts;
    }

    // UPDATE
    public String updateContact(String targetName, long newNumber) {
        try {
            File file = new File(FILE_NAME);
            if (!file.exists()) {
                return "Error: El archivo de contactos no existe.";
            }

            boolean found = false;
            try (RandomAccessFile raf = new RandomAccessFile(file, "rw")) {
                while (raf.getFilePointer() < raf.length()) {
                    String line = raf.readLine();
                    if (line == null || line.trim().isEmpty()) continue;

                    String[] parts = line.split("!");
                    if (parts[0].equalsIgnoreCase(targetName)) {
                        found = true;
                        break;
                    }
                }
            }

            if (found) {
                File tmpFile = new File("temp.txt");
                try (RandomAccessFile raf = new RandomAccessFile(file, "rw");
                     RandomAccessFile tmpraf = new RandomAccessFile(tmpFile, "rw")) {

                    while (raf.getFilePointer() < raf.length()) {
                        String line = raf.readLine();
                        if (line == null || line.trim().isEmpty()) continue;

                        int index = line.indexOf('!');
                        String name = line.substring(0, index);

                        if (name.equalsIgnoreCase(targetName)) {
                            line = name + "!" + newNumber;
                        }

                        tmpraf.writeBytes(line);
                        tmpraf.writeBytes(System.lineSeparator());
                    }

                    raf.seek(0);
                    tmpraf.seek(0);

                    while (tmpraf.getFilePointer() < tmpraf.length()) {
                        raf.writeBytes(tmpraf.readLine());
                        raf.writeBytes(System.lineSeparator());
                    }

                    raf.setLength(tmpraf.length());
                }
                tmpFile.delete();
                return "Contacto actualizado exitosamente.";
            } else {
                return "Error: El contacto '" + targetName + "' no fue encontrado.";
            }
        } catch (IOException | NumberFormatException e) {
            return "Error al actualizar el contacto: " + e.getMessage();
        }
    }

    // DELETE
    public String deleteContact(String targetName) {
        try {
            File file = new File(FILE_NAME);
            if (!file.exists()) {
                return "Error: El archivo de contactos no existe.";
            }

            boolean found = false;
            try (RandomAccessFile raf = new RandomAccessFile(file, "rw")) {
                while (raf.getFilePointer() < raf.length()) {
                    String line = raf.readLine();
                    if (line == null || line.trim().isEmpty()) continue;

                    String[] parts = line.split("!");
                    if (parts[0].equalsIgnoreCase(targetName)) {
                        found = true;
                        break;
                    }
                }
            }

            if (found) {
                File tmpFile = new File("temp.txt");
                try (RandomAccessFile raf = new RandomAccessFile(file, "rw");
                     RandomAccessFile tmpraf = new RandomAccessFile(tmpFile, "rw")) {

                    while (raf.getFilePointer() < raf.length()) {
                        String line = raf.readLine();
                        if (line == null || line.trim().isEmpty()) continue;

                        int index = line.indexOf('!');
                        String name = line.substring(0, index);

                        if (name.equalsIgnoreCase(targetName)) {
                            continue; // Omite el contacto a eliminar
                        }

                        tmpraf.writeBytes(line);
                        tmpraf.writeBytes(System.lineSeparator());
                    }

                    raf.seek(0);
                    tmpraf.seek(0);

                    while (tmpraf.getFilePointer() < tmpraf.length()) {
                        raf.writeBytes(tmpraf.readLine());
                        raf.writeBytes(System.lineSeparator());
                    }

                    raf.setLength(tmpraf.length());
                }
                tmpFile.delete();
                return "Contacto eliminado exitosamente.";
            } else {
                return "Error: El contacto '" + targetName + "' no fue encontrado.";
            }
        } catch (IOException | NumberFormatException e) {
            return "Error al eliminar el contacto: " + e.getMessage();
        }
    }
}