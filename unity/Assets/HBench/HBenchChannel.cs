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
            using (var message = new OutgoingMessage())
            {
                message.WriteString(JsonConvert.SerializeObject(payload));
                QueueMessageToSend(message);
            }
        }
    }
}
