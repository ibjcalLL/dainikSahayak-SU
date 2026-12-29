package in.dainiksahayak.supremeultra;

import android.Manifest;
import android.content.Intent;
import android.os.Bundle;
import android.speech.RecognitionListener;
import android.speech.RecognizerIntent;
import android.speech.SpeechRecognizer;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;
import java.util.ArrayList;
import java.util.Locale;
import java.util.UUID;

@CapacitorPlugin(
    name = "SystemSpeechEngine",
    permissions = {@Permission(alias = "microphone", strings = {Manifest.permission.RECORD_AUDIO})}
)
public class SystemSpeechEnginePlugin extends Plugin {
    private TextToSpeech textToSpeech;
    private boolean ttsReady = false;
    private SpeechRecognizer recognizer;
    private PluginCall pendingListenCall;

    @Override
    public void load() {
        textToSpeech = new TextToSpeech(getContext(), status -> {
            ttsReady = status == TextToSpeech.SUCCESS;
        });
    }

    @PluginMethod
    public void speak(PluginCall call) {
        String text = call.getString("text", "");
        String languageTag = call.getString("language", "en-IN");
        if (text.trim().isEmpty() || text.length() > 12000) {
            call.reject("Speech text must contain 1 to 12000 characters.");
            return;
        }
        if (!ttsReady || textToSpeech == null) {
            call.reject("Android text-to-speech engine is not ready.");
            return;
        }
        Locale locale = Locale.forLanguageTag(languageTag);
        int availability = textToSpeech.isLanguageAvailable(locale);
        if (availability < TextToSpeech.LANG_AVAILABLE) {
            JSObject result = new JSObject();
            result.put("spoken", false);
            result.put("reason", "language_data_unavailable");
            call.resolve(result);
            return;
        }
        textToSpeech.setLanguage(locale);
        int status = textToSpeech.speak(text, TextToSpeech.QUEUE_FLUSH, new Bundle(), UUID.randomUUID().toString());
        if (status == TextToSpeech.ERROR) {
            call.reject("Android text-to-speech could not start.");
            return;
        }
        JSObject result = new JSObject();
        result.put("spoken", true);
        result.put("engine", "android_text_to_speech");
        result.put("language", languageTag);
        call.resolve(result);
    }

    @PluginMethod
    public void stopSpeaking(PluginCall call) {
        if (textToSpeech != null) textToSpeech.stop();
        call.resolve();
    }

    @PluginMethod
    public void listen(PluginCall call) {
        if (!SpeechRecognizer.isRecognitionAvailable(getContext())) {
            call.reject("Android speech recognition service is unavailable.");
            return;
        }
        if (getPermissionState("microphone") != com.getcapacitor.PermissionState.GRANTED) {
            requestPermissionForAlias("microphone", call, "microphonePermissionCallback");
            return;
        }
        startListening(call);
    }

    @PermissionCallback
    private void microphonePermissionCallback(PluginCall call) {
        if (getPermissionState("microphone") == com.getcapacitor.PermissionState.GRANTED) {
            startListening(call);
        } else {
            call.reject("Microphone permission was not granted.");
        }
    }

    private void startListening(PluginCall call) {
        if (pendingListenCall != null) {
            pendingListenCall.reject("A speech recognition session is already active.");
            pendingListenCall = null;
        }
        if (recognizer != null) recognizer.destroy();
        String languageTag = call.getString("language", "en-IN");
        pendingListenCall = call;
        recognizer = SpeechRecognizer.createSpeechRecognizer(getContext());
        recognizer.setRecognitionListener(new RecognitionListener() {
            @Override public void onResults(Bundle results) {
                ArrayList<String> matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
                PluginCall active = pendingListenCall;
                pendingListenCall = null;
                if (active != null) {
                    JSObject response = new JSObject();
                    response.put("transcript", matches != null && !matches.isEmpty() ? matches.get(0) : "");
                    response.put("language", languageTag);
                    response.put("engine", "android_speech_recognizer");
                    active.resolve(response);
                }
                releaseRecognizer();
            }
            @Override public void onError(int error) {
                PluginCall active = pendingListenCall;
                pendingListenCall = null;
                if (active != null) active.reject("Android speech recognition failed (code " + error + ").");
                releaseRecognizer();
            }
            @Override public void onReadyForSpeech(Bundle params) {}
            @Override public void onBeginningOfSpeech() {}
            @Override public void onRmsChanged(float rmsdB) {}
            @Override public void onBufferReceived(byte[] buffer) {}
            @Override public void onEndOfSpeech() {}
            @Override public void onPartialResults(Bundle partialResults) {}
            @Override public void onEvent(int eventType, Bundle params) {}
        });
        Intent intent = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, languageTag);
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_PREFERENCE, languageTag);
        intent.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, false);
        intent.putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1);
        recognizer.startListening(intent);
    }

    @PluginMethod
    public void stopListening(PluginCall call) {
        if (recognizer != null) recognizer.cancel();
        if (pendingListenCall != null) {
            pendingListenCall.reject("Speech recognition was cancelled.");
            pendingListenCall = null;
        }
        releaseRecognizer();
        call.resolve();
    }

    private void releaseRecognizer() {
        if (recognizer != null) {
            recognizer.destroy();
            recognizer = null;
        }
    }

    @Override
    protected void handleOnDestroy() {
        releaseRecognizer();
        if (textToSpeech != null) {
            textToSpeech.stop();
            textToSpeech.shutdown();
            textToSpeech = null;
        }
        super.handleOnDestroy();
    }
}
