import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We want to add the AI Tinkering project to the portfolio list.
# Let's insert it right after the first project "Integrated Intelligence Reporting".
# Or, let's just prepend it or append it to the grid.
# Finding the start of the grid:
# <div data-uk-grid="{controls: '#work'}">

new_project = """
                            <!-- Work -->
							<div class="work uk-width-small-1-1 uk-width-medium-1-1 frontbanner" data-uk-filter="filter-web">

						          <div class="imgfront">
								<!-- Work Image -->
								<img src="https://via.placeholder.com/1200x600/333333/FFFFFF?text=AI+Tinkering+Thumbnail" alt="Illustration" class="ws4front" style="width: 100%;" />
								<!-- End Work Image -->

								</div>

                                <a href="ai-tinkering.html" target="_blank">
									<!-- Hover -->
									<div class="hover">

										<!-- Icon -->
										<i class="ion-ios-eye-outline gray2"></i>

											<!-- Title -->
											<p class="white montserrat  ultrabold f-extra-expanded uppercase"></p>



									</div>
									<!-- End Hover -->
                                </a>
								<!-- End Hover Lightbox -->

							</div>




                                <!-- Post Title -->
                                <div class="description">
									<h3 class="portfoliotitle"><a href="ai-tinkering.html">AI tinkering</a></h3>


									<!-- Post Snippet -->
									<p class="portfoliosubtitle">
                                    Exploring Artificial Intelligence • 2025
									</p>
									<!-- End Post Snippet -->

									<!-- Button -->
									<a href="ai-tinkering.html" class="button">>   Read more</a>
                                </div>

                            <!-- End Work -->
"""

# Let's insert it right after <div data-uk-grid="{controls: '#work'}">
if '<div data-uk-grid="{controls: \'#work\'}">' in content:
    content = content.replace(
        '<div data-uk-grid="{controls: \'#work\'}">',
        '<div data-uk-grid="{controls: \'#work\'}">\n' + new_project
    )
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated index.html")
else:
    print("Could not find the work grid insertion point.")
