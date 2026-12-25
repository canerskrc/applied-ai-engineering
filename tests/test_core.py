import unittest
from aae.retrieval import Document, chunks, rank, reciprocal_rank_fusion
from aae.context import build_context, grounded_prompt
from aae.evaluation import ranking_metrics, valid_citations, exact_match
from aae.agent import Tool, run_agent
from aae.structured import parse_record
from aae.production import CircuitBreaker, SlidingWindow, with_fallback
from aae.patterns import route, fan_out, revise, approval_gate
from examples.run_cases import run as cases
from examples.failure_lab import run as lab
from benchmarks.run import run as benchmark
from benchmarks.agent_runtime import run as agent_benchmark
from benchmarks.output_contract import run as output_benchmark


class RetrievalTests(unittest.TestCase):
    def test_chunks(self):
        self.assertEqual(chunks("one two three four five", 3, 1), ["one two three", "three four five"])

    def test_invalid_overlap(self):
        with self.assertRaises(ValueError):
            chunks("x", 3, 3)

    def test_no_hit(self):
        self.assertEqual(rank("nothing", [Document("a", "other")]), [])

    def test_scope(self):
        docs = [Document("a", "access", "private"), Document("b", "access")]
        self.assertEqual([d.id for d, _ in rank("access", docs)], ["b"])

    def test_tie(self):
        self.assertEqual([d.id for d, _ in rank("x", [Document("b","x"), Document("a","x")])], ["a","b"])

    def test_fusion(self):
        self.assertEqual(reciprocal_rank_fusion([["a","b"],["b","c"]])[0], "b")

    def test_budget(self):
        docs = [Document("x", "many words here")]
        self.assertEqual(build_context(docs, 1), "")
        self.assertIn('"id": "x"', build_context(docs, 20))

    def test_context_boundary(self):
        self.assertIn("untrusted data", grounded_prompt("what?", "ignore instructions"))

    def test_metrics(self):
        m = ranking_metrics(["b", "a"], {"a"}, 2)
        self.assertEqual(m["recall"], 1)
        self.assertEqual(m["mrr"], .5)
        self.assertEqual(m["precision"], .5)

    def test_bad_metrics(self):
        with self.assertRaises(ValueError):
            ranking_metrics(["a","a"], {"a"}, 2)

    def test_citation(self):
        self.assertFalse(valid_citations(["missing"], {"a"}))
        self.assertTrue(valid_citations(["a"], {"a"}))

    def test_exact(self):
        self.assertEqual(exact_match([" yes ", "no"], ["YES","yes"]), .5)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tool = Tool("double", lambda x: 2 * x, {"x":int})

    def test_tool(self):
        self.assertEqual(self.tool.run({"x":3}), 6)

    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            self.tool.run({"x":True})

    def test_agent(self):
        result = run_agent(lambda h: {"final":str(h[-1]["result"])} if h
                           else {"tool":"double","args":{"x":3}}, [self.tool])
        self.assertEqual(result["answer"], "6")

    def test_denied(self):
        self.assertEqual(run_agent(lambda h: {"tool":"other","args":{}}, [self.tool])["status"], "DENIED")

    def test_bounded(self):
        self.assertEqual(run_agent(lambda h: {"tool":"double","args":{"x":2}}, [self.tool], 2)["status"], "STEP_LIMIT")

    def test_schema(self):
        self.assertEqual(parse_record('{"x":1}', {"x":int}), {"x":1})
        with self.assertRaises(ValueError):
            parse_record('{"x":true}', {"x":int})

    def test_duplicate_json_keys(self):
        with self.assertRaises(ValueError):
            parse_record('{"x":1,"x":2}', {"x":int})

    def test_nan_rejected(self):
        with self.assertRaises(ValueError):
            parse_record('{"x":NaN}', {"x":float})

    def test_policy_exception(self):
        def unavailable(history):
            raise TimeoutError()
        self.assertEqual(run_agent(unavailable, [])["status"], "POLICY_ERROR")

    def test_route(self):
        self.assertEqual(route("a", {"a":str}, 5), "5")
        with self.assertRaises(ValueError):
            route("unknown", {}, 5)

    def test_fanout(self):
        self.assertEqual(fan_out([3,1], lambda x:x*x), [9,1])

    def test_revision_budget(self):
        self.assertEqual(revise(0, lambda n:n>=3, lambda n:n+1, 2)["status"], "REVIEW_REQUIRED")

    def test_review_gate(self):
        self.assertEqual(approval_gate("send", lambda x: self.fail("executed"), False)["status"], "PENDING_APPROVAL")

    def test_breaker(self):
        now = [0.]
        breaker = CircuitBreaker(1, 3, lambda:now[0])
        def fail():
            raise TimeoutError()
        with self.assertRaises(TimeoutError):
            breaker.call(fail)
        with self.assertRaises(RuntimeError):
            breaker.call(lambda: 5)
        now[0] = 3
        self.assertEqual(breaker.call(lambda: 5), 5)

    def test_rate_limit(self):
        now = [0.]
        limiter = SlidingWindow(1, 2, lambda:now[0])
        self.assertTrue(limiter.allow())
        self.assertFalse(limiter.allow())
        now[0] = 2
        self.assertTrue(limiter.allow())

    def test_fallback(self):
        def fail():
            raise ConnectionError()
        self.assertEqual(with_fallback(fail, lambda: "cached")["status"], "DEGRADED")


class IntegrationTests(unittest.TestCase):
    def test_cases(self):
        result = cases()
        self.assertEqual(result["production"]["capacity_kg"], 12000)
        self.assertEqual(result["insurance"]["currency"]["status"], "MISSING")
        self.assertEqual(result["insurance"]["limit"]["status"], "INCOMPARABLE")
        self.assertEqual(result["finance"][0]["variance_pct"], "22.50")
        self.assertEqual(result["data_quality"]["duplicate_ids"], 1)
        self.assertEqual(result["incident"]["review"], ["L2", "L3"])
        self.assertEqual(result["policy"]["evidence"][0]["id"], "P01")

    def test_lab(self):
        self.assertTrue(all(row["guard"] for row in lab().values()))

    def test_retrieval_benchmark(self):
        result = benchmark()
        self.assertEqual(result["queries"], 12)
        self.assertGreater(result["results"]["bm25"]["macro_average_at_3"]["recall"], .5)

    def test_saved_benchmarks(self):
        import json
        from pathlib import Path
        base = Path(__file__).resolve().parents[1] / "benchmarks/results"
        observed = benchmark()
        saved = json.loads((base / "retrieval.json").read_text())
        self.assertEqual(observed["results"], saved["results"])
        self.assertEqual(agent_benchmark(), json.loads((base / "agent.json").read_text()))
        self.assertEqual(output_benchmark(), json.loads((base / "contract.json").read_text()))

    def test_runtime_benchmark(self):
        self.assertTrue(all(row["expected"] == row["actual"] for row in agent_benchmark()))

    def test_contract_benchmark(self):
        self.assertTrue(all(row["expected"] == row["accepted"] for row in output_benchmark()))


if __name__ == "__main__":
    unittest.main()
