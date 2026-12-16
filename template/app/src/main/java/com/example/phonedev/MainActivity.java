package com.example.phonedev;

import android.app.Activity;
import android.os.Bundle;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.view.Gravity;

public class MainActivity extends Activity {
    private int taps = 0;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setGravity(Gravity.CENTER);
        int pad = (int) (24 * getResources().getDisplayMetrics().density);
        layout.setPadding(pad, pad, pad, pad);

        TextView title = new TextView(this);
        title.setText("Hello from PhoneDev");
        title.setTextSize(26);
        title.setGravity(Gravity.CENTER);

        TextView subtitle = new TextView(this);
        subtitle.setText("You built this app from a phone.\nVersion 1.0");
        subtitle.setTextSize(16);
        subtitle.setGravity(Gravity.CENTER);

        Button button = new Button(this);
        button.setText("Tap me");
        button.setOnClickListener(v -> {
            taps++;
            button.setText("Tapped " + taps + " time" + (taps == 1 ? "" : "s"));
        });

        layout.addView(title);
        layout.addView(subtitle);
        layout.addView(button);
        setContentView(layout);
    }
}
