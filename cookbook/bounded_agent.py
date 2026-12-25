"""python -m cookbook.bounded_agent"""
from aae.agent import Tool, run_agent

if __name__ == "__main__":
    def policy(history):
        return {"final":str(history[-1]["result"])} if history else {"tool":"sum","args":{"a":2,"b":3}}
    print(run_agent(policy, [Tool("sum", lambda a,b:a+b, {"a":int,"b":int})]))
