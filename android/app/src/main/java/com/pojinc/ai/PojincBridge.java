package com.pojinc.ai;

import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.webkit.JavascriptInterface;
import java.io.*;
import java.nio.charset.StandardCharsets;

public final class PojincBridge {
    private final Context context;
    private final File root;

    public PojincBridge(Context context) {
        this.context = context.getApplicationContext();
        this.root = new File(context.getFilesDir(), "pojinc_pc");
        if (!root.exists()) root.mkdirs();
    }

    private File safeFile(String name) throws Exception {
        if (name == null || name.trim().isEmpty()) throw new Exception("Dosya adı boş olamaz.");
        File f = new File(root, name).getCanonicalFile();
        String base = root.getCanonicalPath() + File.separator;
        if (!f.getCanonicalPath().startsWith(base)) throw new Exception("Bu konuma erişilemez.");
        return f;
    }

    @JavascriptInterface
    public String systemInfo() {
        return "POJINC CORE / Android\nÇalışma alanı: " + root.getAbsolutePath()
            + "\nMod: Uygulama içi güvenli dosya sistemi"
            + "\nİnternet: Android bağlantısı üzerinden"
            + "\nAI: Yerel model kurulumu bekleniyor";
    }

    @JavascriptInterface
    public String listFiles() {
        File[] files = root.listFiles();
        if (files == null || files.length == 0) return "(klasör boş)";
        StringBuilder out = new StringBuilder();
        for (File f : files) out.append(f.isDirectory() ? "[DIR] " : "[FILE] ")
            .append(f.getName()).append(f.isFile() ? " (" + f.length() + " bayt)" : "").append("\n");
        return out.toString();
    }

    @JavascriptInterface
    public String runCommand(String line) {
        try {
            if (line == null) return "Komut boş.";
            String s = line.trim();
            if (s.equals("help")) return "Komutlar: help, pwd, ls, mkdir <klasör>, write <dosya> <metin>, cat <dosya>, sysinfo";
            if (s.equals("pwd")) return root.getAbsolutePath();
            if (s.equals("ls")) return listFiles();
            if (s.equals("sysinfo")) return systemInfo();
            if (s.startsWith("mkdir ")) {
                File d = safeFile(s.substring(6).trim());
                if (d.exists()) return "Zaten mevcut.";
                return d.mkdirs() ? "Klasör oluşturuldu: " + d.getName() : "Klasör oluşturulamadı.";
            }
            if (s.startsWith("write ")) {
                String rest = s.substring(6).trim();
                int split = rest.indexOf(' ');
                if (split < 1) return "Kullanım: write dosya.txt metin";
                File f = safeFile(rest.substring(0, split));
                File parent = f.getParentFile();
                if (parent != null && !parent.exists()) parent.mkdirs();
                try (FileOutputStream out = new FileOutputStream(f)) {
                    out.write(rest.substring(split + 1).getBytes(StandardCharsets.UTF_8));
                }
                return "Kaydedildi: " + f.getName();
            }
            if (s.startsWith("cat ")) {
                File f = safeFile(s.substring(4).trim());
                if (!f.isFile()) return "Dosya bulunamadı.";
                if (f.length() > 262144) return "Dosya çok büyük (en fazla 256 KB okunabilir).";
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                try (InputStream in = new FileInputStream(f)) {
                    byte[] buffer = new byte[4096]; int n;
                    while ((n = in.read(buffer)) != -1) out.write(buffer, 0, n);
                }
                return new String(out.toByteArray(), StandardCharsets.UTF_8);
            }
            return "Bilinmeyen komut. Komutları görmek için help yaz.";
        } catch (Exception e) {
            return "Hata: " + e.getMessage();
        }
    }

    @JavascriptInterface
    public boolean openWeb(String address) {
        try {
            String value = address == null ? "" : address.trim();
            if (value.isEmpty()) return false;
            if (!value.startsWith("https://") && !value.startsWith("http://"))
                value = "https://www.google.com/search?q=" + Uri.encode(value);
            Intent intent = new Intent(Intent.ACTION_VIEW, Uri.parse(value));
            intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            context.startActivity(intent);
            return true;
        } catch (Exception e) {
            return false;
        }
    }
}
