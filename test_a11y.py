import os
import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        files_to_test = [
            'contact.html', 'dashboard.html', 'index.html',
            'misc.html', 'object.html', 'reportdocument.html',
            'reporting.html', 'self_storage.html'
        ]

        for file_name in files_to_test:
            file_path = f"file://{os.path.abspath(file_name)}"
            await page.goto(file_path)

            # Check navigation toggle
            nav_toggle = page.locator('button.navbar-toggle')
            toggle_count = await nav_toggle.count()
            if toggle_count > 0:
                toggle_aria = await nav_toggle.first.get_attribute('aria-label')
                assert toggle_aria == 'Toggle navigation', f"{file_name}: nav toggle missing/wrong aria-label: {toggle_aria}"
            else:
                print(f"Warning: No navbar-toggle found in {file_name}")

            # Check LinkedIn links
            # The structure is <a href="...linkedin.com..."><i class="fa fa-linkedin..."></i></a>
            linkedin_links = page.locator('a[href*="linkedin.com"]')
            link_count = await linkedin_links.count()
            if link_count > 0:
                for i in range(link_count):
                    link = linkedin_links.nth(i)
                    # We are mostly interested in the ones with icon
                    inner_html = await link.inner_html()
                    if 'fa-linkedin' in inner_html:
                        link_aria = await link.get_attribute('aria-label')
                        assert link_aria == 'LinkedIn Profile' or 'LinkedIn' in (await link.text_content()), f"{file_name}: LinkedIn link missing/wrong aria-label: {link_aria}"
            else:
                print(f"Warning: No LinkedIn link found in {file_name}")

            print(f"{file_name} passed checks.")

        await browser.close()

if __name__ == '__main__':
    asyncio.run(run())
