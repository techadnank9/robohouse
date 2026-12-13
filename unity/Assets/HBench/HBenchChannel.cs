using System;
using System.Collections.Generic;
using Newtonsoft.Json;
using Newtonsoft.Json.Linq;
using Unity.MLAgents.SideChannels;

namespace HBench
{
    public sealed class HBenchChannel : SideChannel
    {
        public readonly Queue<JObject> Commands = new Queue<JObject>();
        public HBenchChannel() { ChannelId = new Guid("9ccfcba2-26b1-4d94-a6ac-97d18095d234"); }
        protected override void OnMessageReceived(IncomingMessage message)
        {
            // Scene loads and physics must happen outside the communicator callback.
            try { Commands.Enqueue(JObject.Parse(message.ReadString())); }
            catch (Exception e) { Send(new { type = "error", message = e.Message }); }
        }
        public void Send(object payload)
        {
            var json = JToken.FromObject(payload);
            ValidateNumbers(json);
            using (var message = new OutgoingMessage())
            {
                message.WriteString(json.ToString(Formatting.None));
                QueueMessageToSend(message);
            }
        }
        static void ValidateNumbers(JToken token)
        {
            if (token.Type == JTokenType.Float)
            {
                double value = token.Value<double>();
                if (double.IsNaN(value) || double.IsInfinity(value))
                    throw new JsonSerializationException("HBench cannot send non-finite simulation values");
            }
            foreach (var child in token.Children()) ValidateNumbers(child);
        }
    }
}
