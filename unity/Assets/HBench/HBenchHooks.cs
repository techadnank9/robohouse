using System.Collections.Generic;

namespace HBench
{
    public interface IHumanoidController
    {
        void Init(int seed);
        void Tick(float dt);
        string Name { get; }
        string Checksum { get; }
    }
    public interface ISeededTaskSetup
    {
        void Setup(System.Random rng, Dictionary<string, object> parameters);
    }
    public interface ITaskSuccess
    {
        bool Succeeded();
        bool Failed(out string reason);
    }
}
