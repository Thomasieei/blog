from pathlib import Path
import subprocess,sys
def production_tools(root):
    root=Path(root).resolve()
    def file(name):
        p=(root/name).resolve()
        if not p.is_relative_to(root) or not p.is_file(): raise ValueError("invalid workspace file")
        return p
    def run(args,timeout):
        p=subprocess.run(args,cwd=root,capture_output=True,text=True,timeout=timeout)
        return {"code":p.returncode,"stdout":p.stdout[-4000:],"stderr":p.stderr[-4000:]}
    def syntax(name):
        import ast
        ast.parse(file(name).read_text(encoding="utf-8"))
        return {"valid":True}
    def blender_version(): return run(["blender","--version"],15)
    def android_version(): return run(["adb","version"],15)
    def browser_title(name):
        from playwright.sync_api import sync_playwright
        html=file(name).read_text(encoding="utf-8")
        with sync_playwright() as p:
            browser=p.chromium.launch()
            try:
                page=browser.new_page()
                page.route("**/*",lambda route:route.abort())
                page.set_content(html,timeout=5000)
                return {"title":page.title()}
            finally: browser.close()
    return {"python_syntax":syntax,"blender_version":blender_version,"android_version":android_version,"browser_title":browser_title}
