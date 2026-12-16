package com.pojinc.ai;

import android.content.Context;
import android.net.ConnectivityManager;
import android.net.Network;
import android.os.Build;
import java.io.*;
import java.nio.charset.StandardCharsets;
import org.json.JSONArray;
import org.json.JSONObject;

/** POJINC'in NOVA'dan bağımsız yerel işletim çekirdeği. */
public final class PojincKernel {
    private final Context context;
    private final File root;
    private final File taskFile;

    public PojincKernel(Context context) {
        this.context = context.getApplicationContext();
        root = new File(context.getFilesDir(), "pojinc_pc");
        if (!root.exists()) root.mkdirs();
        taskFile = new File(root, "tasks.json");
    }

    public String info() {
        return "POJINC CORE\nPlatform: Android " + Build.VERSION.RELEASE
            + "\nMimari: " + Build.SUPPORTED_ABIS[0]
            + "\nÇekirdek: POJINC Native Core"
            + "\nÇalışma alanı: " + root.getAbsolutePath()
            + "\nAğ: " + (hasInternetNetwork() ? "bağlı (internet erişimi ayrıca doğrulanır)" : "bağlantı yok")
            + "\nAI motoru: bağımsız / takılabilir";
    }

    private boolean hasInternetNetwork() {
        try {
            ConnectivityManager cm = (ConnectivityManager) context.getSystemService(Context.CONNECTIVITY_SERVICE);
            if (cm == null) return false;
            if (Build.VERSION.SDK_INT >= 23) {
                Network n = cm.getActiveNetwork();
                return n != null && cm.getNetworkCapabilities(n) != null;
            }
            return cm.getActiveNetworkInfo() != null && cm.getActiveNetworkInfo().isConnected();
        } catch (Exception ignored) { return false; }
    }

    private File resolve(String name) throws Exception {
        if (name == null || name.trim().isEmpty()) throw new Exception("Dosya adı boş olamaz.");
        File f = new File(root, name).getCanonicalFile();
        String base = root.getCanonicalPath() + File.separator;
        if (!f.getCanonicalPath().startsWith(base)) throw new Exception("Çalışma alanı dışına çıkılamaz.");
        return f;
    }

    public String files() {
        File[] entries = root.listFiles();
        if (entries == null || entries.length == 0) return "(çalışma alanı boş)";
        StringBuilder out = new StringBuilder();
        for (File f : entries) out.append(f.isDirectory() ? "[KLASÖR] " : "[DOSYA] ")
            .append(f.getName()).append(f.isFile() ? " (" + f.length() + " bayt)" : "").append("\n");
        return out.toString();
    }

    private JSONArray tasks() {
        try {
            if (!taskFile.exists()) return new JSONArray();
            return new JSONArray(read(taskFile));
        } catch (Exception ignored) { return new JSONArray(); }
    }

    private String taskCommand(String arg) throws Exception {
        String[] parts = arg.trim().split("\\s+", 2);
        String action = parts[0].toLowerCase();
        JSONArray rows = tasks();
        if (action.equals("list")) return rows.length() == 0 ? "Görev yok." : rows.toString(2);
        if (action.equals("add")) {
            if (parts.length < 2 || parts[1].trim().isEmpty()) return "Kullanım: task add görev açıklaması";
            JSONObject item = new JSONObject();
            item.put("id", System.currentTimeMillis());
            item.put("title", parts[1].trim());
            item.put("done", false);
            rows.put(item);
            writeText(taskFile, rows.toString(2));
            return "Görev çekirdeğe kaydedildi.";
        }
        if (action.equals("done")) {
            if (parts.length < 2) return "Kullanım: task done ID";
            long id = Long.parseLong(parts[1]);
            for (int i = 0; i < rows.length(); i++) {
                JSONObject item = rows.getJSONObject(i);
                if (item.optLong("id") == id) {
                    item.put("done", true);
                    writeText(taskFile, rows.toString(2));
                    return "Görev tamamlandı olarak işaretlendi.";
                }
            }
            return "Görev ID bulunamadı.";
        }
        return "Kullanım: task add <açıklama> | task list | task done <ID>";
    }

    private String read(File file) throws Exception {
        if (!file.isFile()) throw new Exception("Dosya bulunamadı.");
        if (file.length() > 262144) throw new Exception("Dosya 256 KB sınırını aşıyor.");
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        try (InputStream in = new FileInputStream(file)) {
            byte[] buffer = new byte[4096]; int count;
            while ((count = in.read(buffer)) != -1) out.write(buffer, 0, count);
        }
        return new String(out.toByteArray(), StandardCharsets.UTF_8);
    }

    private void writeText(File file, String value) throws Exception {
        File parent = file.getParentFile();
        if (parent != null && !parent.exists() && !parent.mkdirs()) throw new Exception("Klasör oluşturulamadı.");
        try (FileOutputStream out = new FileOutputStream(file)) {
            out.write(value.getBytes(StandardCharsets.UTF_8));
        }
    }

    public String execute(String input) {
        try {
            if (input == null) return "Komut boş.";
            String s = input.trim();
            if (s.equals("help")) return "POJINC çekirdek komutları:\nhelp, status, pwd, ls, mkdir <klasör>, write <dosya> <metin>, cat <dosya>, task add <açıklama>, task list, task done <ID>";
            if (s.equals("status") || s.equals("sysinfo")) return info();
            if (s.equals("pwd")) return root.getAbsolutePath();
            if (s.equals("ls")) return files();
            if (s.startsWith("task ")) return taskCommand(s.substring(5));
            if (s.startsWith("mkdir ")) {
                File d = resolve(s.substring(6).trim());
                return d.exists() ? "Zaten mevcut." : (d.mkdirs() ? "Klasör oluşturuldu." : "Klasör oluşturulamadı.");
            }
            if (s.startsWith("write ")) {
                String rest = s.substring(6).trim(); int split = rest.indexOf(' ');
                if (split < 1) return "Kullanım: write dosya.txt metin";
                File f = resolve(rest.substring(0, split));
                writeText(f, rest.substring(split + 1));
                return "Dosya kaydedildi: " + f.getName();
            }
            if (s.startsWith("cat ")) return read(resolve(s.substring(4).trim()));
            return "Bilinmeyen komut. help yaz.";
        } catch (Exception e) {
            return "Çekirdek hatası: " + (e.getMessage() == null ? e.getClass().getSimpleName() : e.getMessage());
        }
    }
}
