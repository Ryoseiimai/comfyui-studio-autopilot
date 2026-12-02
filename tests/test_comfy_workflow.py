from lib.comfy_workflow import build_sdxl_txt2img_workflow as b


def test_graph_links_resolve():
    w = b("a calm lake", ckpt_name="x.safetensors", seed=7)
    assert w["1"]["inputs"]["ckpt_name"] == "x.safetensors"
    assert w["5"]["inputs"]["seed"] == 7
    for n in w.values():
        for v in n["inputs"].values():
            if isinstance(v, list):
                assert v[0] in w


def test_prompt_set():
    assert b("p", "n")["2"]["inputs"]["text"] == "p"
    assert b("p", "n")["3"]["inputs"]["text"] == "n"
