package com.pojinc.ai;

import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.webkit.JavascriptInterface;

public final class PojincBridge {
    private final Context context;
    private final PojincKernel kernel;

    public PojincBridge(Context context) {
        this.context = context.getApplicationContext();
        this.kernel = new PojincKernel(this.context);
    }

    @JavascriptInterface
    public String systemInfo() { return kernel.info(); }

    @JavascriptInterface
    public String listFiles() { return kernel.files(); }

    @JavascriptInterface
    public String runCommand(String command) { return kernel.execute(command); }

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
