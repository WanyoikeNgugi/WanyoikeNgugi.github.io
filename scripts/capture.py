"""Take the screenshots used on the football-intelligence page."""
import os
import sys

from playwright.sync_api import sync_playwright

OUT, REPO, SITE = sys.argv[1:4]
API, APP, AIRFLOW = "http://localhost:8000", "http://localhost:8501", "http://localhost:8080"


def shot(page, name):
    page.screenshot(path=os.path.join(OUT, f"{name}.png"))
    print("saved", name)


with sync_playwright() as p:
    ctx = p.chromium.launch().new_context(
        viewport={"width": 1280, "height": 800}, device_scale_factor=1.5
    )
    page = ctx.new_page()
    if os.environ.get("SWAGGER_DIR"):  # offline copy of the API docs assets
        page.route(
            "**cdn.jsdelivr.net/**",
            lambda r: r.fulfill(
                path=os.path.join(
                    os.environ["SWAGGER_DIR"], r.request.url.split("/")[-1]
                )
            ),
        )

    page.goto(f"{API}/docs")
    page.wait_for_selector(".opblock")
    page.wait_for_timeout(500)
    shot(page, "api")

    op = "#operations-default-predict_points_predict_points_get"
    page.click(f"{op} .opblock-summary-control")
    page.click(f"{op} .try-out button")
    page.click(f"{op} .execute")
    page.wait_for_selector(f"{op} .live-responses-table")
    page.wait_for_timeout(1000)
    page.evaluate(
        "s => {document.querySelector(s).scrollIntoView(); scrollBy(0, -20)}",
        f"{op} .live-responses-table",
    )
    page.wait_for_timeout(300)
    shot(page, "api_predict")

    page.goto(f"file://{REPO}/football_dbt/target/static_index.html#!/overview?g_v=1")
    page.wait_for_timeout(7000)
    shot(page, "dbt")

    page.set_viewport_size({"width": 1280, "height": 560})
    page.goto(APP)
    page.wait_for_selector("input")
    page.wait_for_timeout(2000)
    shot(page, "app")

    page.set_viewport_size({"width": 1760, "height": 560})
    page.goto(f"{AIRFLOW}/dags/fpl_gameweek_pipeline")
    page.wait_for_timeout(8000)
    page.click('[aria-label^="Show Graph"]')
    page.wait_for_timeout(3000)
    page.click('[aria-label="Collapse Details Panel"]')
    page.wait_for_timeout(1500)
    page.click(".react-flow__controls-fitview")
    page.wait_for_timeout(1000)
    page.click(".react-flow__controls-zoomout")
    page.mouse.move(850, 520)
    page.wait_for_timeout(2500)
    shot(page, "airflow")

    # link preview for LinkedIn: the pitch at 1200 x 630
    page = ctx.browser.new_context(
        viewport={"width": 1200, "height": 630}, reduced_motion="reduce"
    ).new_page()
    page.goto(f"{SITE}/football-intelligence/")
    page.add_style_tag(
        content="nav,.lead,.links{display:none!important}header.top{padding:20px 24px 14px!important}"
        ".wide{height:530px!important}"
    )
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(1500)
    shot(page, "cover")
