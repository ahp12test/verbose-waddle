import re

with open('reportdocument.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Title
content = re.sub(r'<title>.*?</title>', '<title>AI</title>', content)

# Replace Header
content = re.sub(r'<h2 class="top">.*?</h2>', '<h2 class="top">AI tinkering</h2>', content)
content = re.sub(r'<h3 class="top">.*?</h3>', '<h3 class="top">Exploring Artificial Intelligence • 2025</h3>', content)

# Keep the general structure of the sections but replace content
# We will just replace the inner HTML of <div id="project"> ... </div> with our generated sections.

# First, let's extract everything before <div id="project">
header_part = content.split('<div id="project">')[0]

# Then extract everything after </div> <!-- End About -->
footer_part = content.split('</div>\n\t\t\t\t<!-- End About -->')[1]

sections_html = """
				<div id="project">

					<!-- Section Content -->
					<div class="section-content bgblack">
						<!-- Row -->
						<div class="row">
							<!-- Column -->
							<div class="col-md-12">
								<!-- Images -->
								<ul class="rslides about-slide">
									<li><img src="https://via.placeholder.com/1200x600/333333/FFFFFF?text=AI+Tinkering+Hero+Image" alt="Hero Image"></li>
								</ul>
								<!-- End Images -->
							</div>
							<!-- End Column -->
						</div>
						<!-- End Row -->
                    </div>
                    <!-- End Section Content -->

					<!-- Row -->
                    <div class="section-content bggrey container">
						<div class="row justify-content-start align-items-center greybg contentitem">
							<div class="col-md-6 projectdescription">
                                <h3 class="projectdescriptionbody">
                                    <p class="projectdescriptiontitle">Overview</p>
                                    Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.<br/> <br/>

                                    <p class="projectdescriptiontitle">Role</p>
                                    UX/UI Designer <br/> <br/>

                                    <p class="projectdescriptiontitle">Year</p>
                                    2025 <br/> <br/>
                                </h3>
                            </div>
                            <div class="col-md-6 projectdescription">
                               <h3 class="projectdescriptionbody">
                                    <p class="projectdescriptiontitle">Goals</p>
                                    <ul>
                                       <li>Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris.</li>
                                       <li>Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore.</li>
                                       <li>Excepteur sint occaecat cupidatat non proident, sunt in culpa.</li>
                                    </ul> <br/>
                                </h3>
                            </div>
				        </div>
					</div>
					<!-- End Row -->

                    <!-- Start Row -->
                    <div class="section-content">
                       <div class="row whitecontainer contentitem">
						<div class="">
                        <p class="title col-md-12"> 1. Discovery and Research</p> <br>
                        </div>
							<div class="col-md-6 projectdescription">
                                <h3 class="projectdescriptionbody">
                                    Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam.
                                </h3>
                                <br>
                            </div>
                            <div class="col-md-6 projectdescription">
                                <img src="https://via.placeholder.com/600x400/CCCCCC/666666?text=Research+Image" alt="Research Placeholder" style="width: 100%;">
                            </div>
                       </div>
                    </div>
                    <!--End Row-->

                    <!-- Start Row -->
                    <div class="section-content bgblack">
				        <div class="row contentitem">
                           <div class="col-md-6" class="textcenter ">
                               <img class="maxw1000" src="https://via.placeholder.com/800x600/555555/FFFFFF?text=Process+Diagram" alt="Process Diagram" style="width: 100%;">
                           </div>
                           <div class="col-md-6 my-auto ">
                               <p class="title white"> 2. Problem Definition</p>
                               <p class="grey projectdescriptionbody">Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.</p> <br>
                           </div>
                        </div>
                    </div>
				    <!-- End Row -->

                    <!-- Start Row -->
                    <div class="section-content">
                       <div class="row contentitem">
                           <div class="col-md-6 padding50">
                               <p class="title"> 3. Solution Development</p>
                               <h3 class="projectdescriptiontitle">Iterative Design</h3>
                               <p class="projectdescriptionbody">
                               Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo.
                               </p>
                           </div>
                           <div class="col-md-6 padding50">
                                <img class="" src="https://via.placeholder.com/600x400/DDDDDD/333333?text=Solution+Image" alt="Solution Image" style="width: 100%;">
                           </div>
                        </div>
                    </div>
                    <!--End Row-->

                    <!-- Start Row -->
                    <div class="section-content bggrey">
                       <div class="row whitecontainer contentitem">
							<div class="col-md-6 projectdescription">
                                <p class="title">4. Outcomes and impact </p>
                                <p class="projectdescriptionbody">
                                Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit, sed quia consequuntur magni dolores eos qui ratione voluptatem sequi nesciunt.
                                </p>
                            </div>
                            <div class="col-md-6 projectdescription">
                                <img src="https://via.placeholder.com/600x400/AAAAAA/FFFFFF?text=Outcomes+Image" alt="Outcomes Image" style="width: 100%;">
                            </div>
                       </div>
                    </div>
                    <!--End Row-->

				</div>
				<!-- End About -->
"""

with open('ai-tinkering.html', 'w', encoding='utf-8') as f:
    f.write(header_part + sections_html + footer_part)

print("Generated ai-tinkering.html")
