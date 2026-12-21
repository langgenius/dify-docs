---
title: App Toolkit
description: Optional features that make your Dify apps more useful
---

Dify apps come with optional features you can enable to improve the end-user experience. Open the **Features** panel in the app editor (**Chat Features** for an Agent) to see what's available for your app type.

<Columns>
  <Column>
    <Frame caption="Features Panel in Chatbots, Legacy Agents, and Text Generators">
      ![Features Panel in Chatbots, Legacy Agents, and Text Generators](/images/use-dify/workflow/app-toolkit-chatbot.png)
    </Frame>
  </Column>
  <Column>
    <Frame caption="Features Panel in Chatflows">
      ![Features Panel in Chatflows](/images/use-dify/workflow/app-toolkit-chatflow.png)
    </Frame>
  </Column>
</Columns>

## Conversation Opener

Set an opening message that greets users at the start of each conversation, with optional suggested questions to guide them toward what the app does well.

You can insert variables into the opening message and suggested questions to personalize the experience.

- In the opening message, type `{` or `/` to insert variables from the picker.

- In suggested questions, type variable names manually in `{{variable_name}}` format.

<Columns>
  <Column>
    <Frame caption="Configuration">
      ![Configuration](/images/use-dify/workflow/conversation-opener-configuration.png)
    </Frame>
  </Column>
  <Column>
    <Frame caption="Web App">
      ![Web App](/images/use-dify/workflow/conversation-opener-webapp.png)
    </Frame>
  </Column>
</Columns>

## Follow-up

When enabled, follow-up questions are generated after each response to help users continue the conversation.

Click **Settings** to pick the model that generates the questions, or write a custom prompt (up to 1,000 characters) to adjust the number, wording, or length of the questions.

## Text to Speech

Convert AI responses to audio. You can configure the language and voice to match your app's audience, and enable **Auto Play** to stream audio automatically as the AI responds.

<Info>
**Text to Speech** uses your workspace's text-to-speech model (set in **Integrations** > **Model Provider** > **Default Models**).

The feature only appears in the **Features** panel when a default TTS model is configured.
</Info>

## Speech to Text

Enable voice input for the chat interface. When enabled, your end users can dictate messages instead of typing by clicking the microphone button.

<Info>
**Speech to Text** uses your workspace's speech-to-text model (set in **Integrations** > **Model Provider** > **Default Models**).

The feature only appears in the **Features** panel when a default STT model is configured.
</Info>

## File Upload

Allow end users to send files at any point during a conversation. You can configure which file types to accept, the upload method, and the maximum number of files per message.

Adjust per-file size limits via these environment variables:

- `UPLOAD_IMAGE_FILE_SIZE_LIMIT` (default: 10 MB)
- `UPLOAD_FILE_SIZE_LIMIT` (default: 15 MB)
- `UPLOAD_AUDIO_FILE_SIZE_LIMIT` (default: 50 MB)
- `UPLOAD_VIDEO_FILE_SIZE_LIMIT` (default: 100 MB)

See [Environment Variables](/en/self-host/deploy/configuration/environments) for details.

## Citations and Attributions

Show the source documents behind AI responses. When enabled, responses that draw from a connected knowledge base display numbered citations linking back to the original documents and chunks.

<Frame>
  ![Citations and Attributions](/images/use-dify/workflow/citations-and-attributions.png)
</Frame>

## Show Thinking

To let end users see the model's thinking in the new [Agent](/en/self-host/use-dify/build/new-agent/overview), turn on **Show thinking**. Each reply then shows the thinking in its **Thinking** section.

The switch works only with models that wrap their thinking in `<think>` tags. To see whether your model does, send a message in [Build mode](/en/self-host/use-dify/build/new-agent/build#build-by-chatting), where the change applies right away. End users see the change on the web app after you publish the agent.

<Info>
The agent's **Logs** show the thinking whether the switch is on or off. The [service API](/en/api-reference/guides/agent) always returns it too, in `agent_thought` events. To follow the switch in your own front end, read `show_thoughts.enabled` from [Get App Parameters](/en/api-reference/applications/get-app-parameters).
</Info>

## Content Moderation

Filter inappropriate content in user inputs, AI outputs, or both. Choose a moderation provider based on your needs:

- **OpenAI Moderation**: Use OpenAI's dedicated moderation model to detect harmful content across multiple categories.

  It checks content with your workspace's OpenAI API key, so add one in **Model Provider**. Without it, each message fails with an error instead of a reply.

- **Keywords**: Define a list of blocked terms. Any match triggers the preset response.

- **Custom Endpoint**: Connect a custom moderation endpoint for your own filtering logic.

When content is flagged, the app replaces it with a preset response that you define.

## Annotation Reply

Define curated Q&A pairs that take priority over LLM responses. When a user's query **semantically** matches an annotation above the score threshold (how closely a query must match), the curated answer is returned directly without calling the LLM.

You can configure the score threshold and the embedding model used for semantic matching.

To create and manage your annotations:

- Convert existing conversations into annotations directly from **Debug & Preview** or **Logs** by clicking the **Add annotation** icon on any LLM response.

    Once a message is annotated, the icon changes to **Edit**, so you can modify the annotation in place.

    <Frame>
      ![Add Annotation Icon](/images/use-dify/workflow/add-annotation-icon.png)
    </Frame>

- In **Annotations**, manually add new Q&A pairs, manage existing annotations, and view hit history. Click `...` to bulk import or bulk export.

    <Frame>
      ![Bulk Annotation Operation](/images/use-dify/workflow/bulk-annotation-operation.png)
    </Frame>

## More Like This

Generate alternative outputs for the same input. Once enabled, each generated result includes a button to produce a variation, so you can explore different responses without re-entering your query.

<Frame>
  ![More Like This](/images/use-dify/workflow/more-like-this.png)
</Frame>

You can generate up to 2 variations per result. Each variation uses additional tokens.