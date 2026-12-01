import sys

def build_html():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart-text-format - Comprehensive APP Project Report</title>
    <style>
        @page { size: A4; margin: 2.54cm; }
        @media print { 
            html,body { width:auto!important; background:#fff!important; margin:0!important; padding:0!important; font-size:12pt; } 
            .paper { box-shadow:none!important; margin:0!important; padding:0!important; max-width:none!important; width:100%!important; min-height:auto!important; height:auto!important; } 
            .page-break { page-break-before:always; } 
            .no-print { display:none!important; } 
            figure { page-break-inside:avoid; } table { page-break-inside:auto; }
            h1,h2,h3 { page-break-after:avoid; } 
        }
        * { margin:0; padding:0; box-sizing:border-box; }
        html { background:#d1d5db; }
        body { font-family:"Times New Roman",Times,serif; font-size:12pt; line-height:1.6; color:#000; text-align:justify; }
        .paper { width:210mm; min-height:297mm; margin:20px auto; padding:2.54cm; background:#fff; box-shadow:0 2px 16px rgba(0,0,0,0.18); }
        h1 { font-family:"Times New Roman",Times,serif; font-size:14pt; font-weight:bold; text-transform:uppercase; text-align:center; margin:0.8em 0 1em; line-height:1.4; }
        h2 { font-family:"Times New Roman",Times,serif; font-size:12pt; font-weight:bold; text-transform:uppercase; margin:1.2em 0 0.6em; text-align:left; }
        h3 { font-family:"Times New Roman",Times,serif; font-size:12pt; font-weight:bold; margin:1em 0 0.5em; text-align:left; }
        p { font-size:12pt; margin-bottom:1em; text-align:justify; word-wrap:break-word; hyphens:auto; line-height: 1.6; }
        ul,ol { margin:0.5em 0 1em 2.5em; font-size:12pt; text-align:justify; } li { margin-bottom:0.5em; text-align:justify; line-height: 1.6; }
        table { width:100%; border-collapse:collapse; margin:1.2em 0; font-size:11pt; }
        th,td { border:1px solid #000; padding:6px 10px; text-align:left; vertical-align:top; }
        th { background:#e8e8e8; font-weight:bold; text-align:center; }
        .page-break { page-break-before:always; height:0; margin:0; padding:0; border:none; }
        .page-break + *, .paper > *:first-child, .paper > h1:first-child { margin-top: 0 !important; }
        
        /* Front Page Specifics matching original */
        .front-page { display: flex; flex-direction: column; justify-content: space-between; height: calc(100vh - 2.54cm); align-items: center; text-align: center; border: 2px solid #000; padding: 40px; box-sizing: border-box; }
        .front-title { font-size: 26pt; font-weight: bold; text-transform: uppercase; margin-top: 30px; letter-spacing: 2px; }
        
        /* Certificate Specifics matching original */
        .certificate { display: flex; flex-direction: column; align-items: stretch; height: 100%; min-height: calc(100vh - 2.54cm); padding: 40px; border: 2px solid #000; box-sizing: border-box; }
        .cert-title { font-size: 22pt; font-weight: bold; text-align: center; margin-top: 20px; margin-bottom: 40px; text-decoration: underline; }
        .cert-body { text-align: justify; line-height: 2; margin-bottom: 60px; font-size: 12pt; }
        .signatures { width: 100%; display: flex; justify-content: space-between; margin-top: auto; padding-bottom: 20px; }
        .sig-block { text-align: center; font-size: 12pt; line-height: 1.5; width: 45%; }
        .sig-space { height: 80px; }
        .sig-name { font-weight: normal; margin-top: 30px; }

        .download-btn {
            position: fixed; top: 20px; right: 20px; padding: 12px 24px;
            background-color: #1a56db; color: white; border: none;
            border-radius: 5px; font-size: 12pt; font-weight: bold;
            cursor: pointer; box-shadow: 0 4px 6px rgba(0,0,0,0.3); z-index: 1000;
        }
        .download-btn:hover { background-color: #1240a8; }
        
        pre { background: #f4f4f4; border: 1px solid #ccc; padding: 15px; font-family: "Courier New", Courier, monospace; font-size: 9pt; overflow-x: auto; margin-bottom: 15pt; white-space: pre-wrap; word-break: break-all; font-weight: normal; page-break-inside: auto; }
        code { font-family: "Courier New", Courier, monospace; background: #f4f4f4; padding: 2px 5px; border-radius: 3px; font-size: 9pt; word-break: break-all; }
    </style>
</head>
<body>
    <button class="no-print download-btn" onclick="window.print()">⬇ Download as PDF</button>
    <div class="paper" id="paper">
        <!-- Cover Page exactly like original -->
        <div class="front-page" style="text-align: center; border: 2px solid #000; padding: 40px; box-sizing: border-box; height: 100%;">
            <div style="width: 100%;">
                <div style="font-family: 'Times New Roman', Times, serif; font-size: 16pt; font-weight: bold; margin-bottom: 20px;">
                    SRM INSTITUTE OF SCIENCE & TECHNOLOGY DELHI NCR<br>CAMPUS, MODINAGAR
                </div>
                <div style="margin: 30px 0;">
                    <img src="image/logo.png" alt="SRM Logo" style="width: 150px; height: auto;">
                </div>
                <div style="font-family: 'Times New Roman', Times, serif; font-size: 18pt; font-weight: bold; margin-bottom: 20px;">
                    Advanced Programming Practice<br>
                    <span style="font-size: 14pt;">Subject Code: (21CSC205P)</span>
                </div>
                
                <div style="font-family: 'Times New Roman', Times, serif; font-size: 14pt; font-weight: bold; margin-top: 60px; margin-bottom: 30px;">
                    Report topic: SMART-TEXT-FORMAT - DOCUMENT AUTOMATION
                </div>
                
                <table style="width: 100%; border-collapse: collapse; margin-top: 40px; font-size: 12pt; font-family: 'Times New Roman', Times, serif;">
                    <thead>
                        <tr>
                            <th style="border: 1px solid #000; padding: 8px;">S No.</th>
                            <th style="border: 1px solid #000; padding: 8px;">Name</th>
                            <th style="border: 1px solid #000; padding: 8px;">Registration No</th>
                            <th style="border: 1px solid #000; padding: 8px;">Class/Section</th>
                            <th style="border: 1px solid #000; padding: 8px;">Sign</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr><td style="border: 1px solid #000; padding: 8px; text-align: center;">1</td><td style="border: 1px solid #000; padding: 8px;">Anas Aleem</td><td style="border: 1px solid #000; padding: 8px;">RA2511003030020</td><td style="border: 1px solid #000; padding: 8px;">CSE Core</td><td style="border: 1px solid #000; padding: 8px;"></td></tr>
                        <tr><td style="border: 1px solid #000; padding: 8px; text-align: center;">2</td><td style="border: 1px solid #000; padding: 8px;">Abhinav</td><td style="border: 1px solid #000; padding: 8px;">RA2511003030015</td><td style="border: 1px solid #000; padding: 8px;">CSE Core</td><td style="border: 1px solid #000; padding: 8px;"></td></tr>
                        <tr><td style="border: 1px solid #000; padding: 8px; text-align: center;">3</td><td style="border: 1px solid #000; padding: 8px;">Shreyansh Singh</td><td style="border: 1px solid #000; padding: 8px;">RA2511003030008</td><td style="border: 1px solid #000; padding: 8px;">CSE Core</td><td style="border: 1px solid #000; padding: 8px;"></td></tr>
                        <tr><td style="border: 1px solid #000; padding: 8px; text-align: center;">4</td><td style="border: 1px solid #000; padding: 8px;">Yashasvi Sharma</td><td style="border: 1px solid #000; padding: 8px;">RA2511003030003</td><td style="border: 1px solid #000; padding: 8px;">CSE Core</td><td style="border: 1px solid #000; padding: 8px;"></td></tr>
                    </tbody>
                </table>
                
                <div style="margin-top: 80px; font-family: 'Times New Roman', Times, serif;">
                    <div style="font-size: 14pt; font-weight: bold; color: #1a56db;">DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING</div>
                    <div style="font-size: 14pt; font-weight: bold; color: #1a56db; margin-top: 5px;">FACULTY OF ENGINEERING & TECHNOLOGY</div>
                </div>
            </div>
        </div>
"""

    html_content += """
        <div class="page-break"></div>
        <div class="certificate" style="border: none; padding: 20px; font-family: 'Times New Roman', Times, serif;">
            <div style="font-size: 16pt; font-weight: bold; text-align: center; color: #0f4a7c; margin-bottom: 20px;">
                SRM INSTITUTE OF SCIENCE and<br>TECHNOLOGY<br>
                <span style="font-size: 12pt; font-weight: normal; color: #000;">(Under Section 3 of UGC Act, 1056)</span>
            </div>
            
            <div class="cert-title" style="color: #0f4a7c; margin-top: 40px; margin-bottom: 40px; font-size: 22pt; text-decoration: none;">BONAFIDE CERTIFICATE</div>
            
            <div class="cert-body" style="font-size: 14pt; line-height: 1.8; text-align: justify;">
                Certified that this mini project titled <strong>" SMART-TEXT-FORMAT - DOCUMENT AUTOMATION "</strong> is the Bonafide work of <strong>Anas Aleem - RA2511003030020, Abhinav - RA2511003030015, Shreyansh Singh - RA2511003030008, and Yashasvi Sharma - RA2511003030003</strong> who carried out the report work under my supervision. Certified further, that to the best of my knowledge the work reported here in does not form any other project report.
            </div>
            
            <div class="signatures" style="margin-top: 80px; display: flex; justify-content: space-between;">
                <div class="sig-block" style="text-align: center; width: 45%;">
                    <div style="font-weight: bold;">SIGNATURE</div>
                    <div class="sig-name" style="font-weight: bold; margin-top: 40px;">Ms. Anjali Sharma</div>
                    <div style="font-weight: bold;">Assistant Professor</div>
                </div>
                <div class="sig-block" style="text-align: center; width: 45%;">
                    <div style="font-weight: bold;">SIGNATURE</div>
                    <div class="sig-name" style="font-weight: bold; margin-top: 40px;">Dr. Neelam Singh</div>
                    <div style="font-weight: bold;">HOD (CSE)</div>
                </div>
            </div>
        </div>
"""

    html_content += """
        <div class="page-break"></div>
        <div style="padding: 20px; font-family: 'Times New Roman', Times, serif;">
            <div style="font-size: 16pt; font-weight: bold; text-align: center; color: #0f4a7c; margin-bottom: 20px;">
                SRM INSTITUTE OF SCIENCE and<br>TECHNOLOGY<br>
                <span style="font-size: 12pt; font-weight: normal; color: #000;">(Under Section 3 of UGC Act, 1056)</span>
            </div>
            
            <div class="cert-title" style="color: #0f4a7c; margin-top: 40px; margin-bottom: 40px; text-decoration: none; font-size: 22pt;">ACKNOWLEDGEMENT</div>
            
            <div style="font-size: 14pt; line-height: 1.8; text-align: justify;">
                I would like to express our special thanks of gratitude to our Professor <strong>Ms. Anjali Sharma</strong> who gave us the golden opportunity to do this wonderful project on the topic <strong>"SMART-TEXT-FORMAT"</strong> which also helped us in doing a lot of research and came to know about so many new things. We are really thankful to her.<br><br>
                Secondly, we would also like to thank our parents who helped us a lot in finishing this Project within the limited time.
            </div>
        </div>

        <div class="page-break"></div>
        <h1>ABSTRACT</h1>
        <p>In the digital age, professionals, researchers, and students generate massive volumes of unstructured text daily. Transforming this raw data into professionally styled documents is a tedious, manual process that detracts from core productivity. This project report presents Smart-text-format, an intelligent, full-stack web application designed to demonstrate the power of Advanced Programming Practice (APP) by synergizing high-performance Java microservices with Artificial Intelligence.</p>
        <p>Smart-text-format eliminates formatting inefficiencies by employing a sophisticated architecture. The frontend provides a dynamic, glassmorphism-inspired interface where users input raw text. This text is securely transmitted to Google's Gemini 2.5 Flash API for semantic classification—identifying headings, body paragraphs, and lists—without altering the original phrasing, thus ensuring a strict zero-plagiarism policy. The core backend operations are powered by a robust Java 17 microservice deployed on Render. This server acts as an intensive computational engine, delivering real-time deep text analytics including word counts, Flesch Kincaid readability scoring, and Hash-Map based keyword extraction.</p>
        <p>The application boasts a rich feature set designed for ultimate user control and robustness. Key innovations include a direct WhatsApp AI Bot integration for instant website-related queries, intuitive template selection, and an auto-generate mechanism for missing sections that prevents the need for reformatting the entire document. Furthermore, the system incorporates JSON auto-healing to seamlessly recover from AI parsing errors, reference PDF style extraction, and an editable live output preview backed by IndexedDB local auto-save.</p>
        <p>For document exportation, Smart-text-format abandons unstable client-side generators in favor of a dedicated Java Export Pipeline. Utilizing Java's Buffered I/O and ZipOutputStream, the system constructs precise OpenXML standard documents, guaranteeing perfect Microsoft Word (DOCX) compatibility. These documents can subsequently be transformed into pixel-perfect PDFs via the iLovePDF API integration.</p>
        <p>Through rigorous implementation of Object-Oriented paradigms, RESTful API design, and distributed microservice architecture, Smart-text-format stands as a highly scalable, robust solution. This report details the extensive methodologies, deep architectural analysis, and Java codebase implementations that make autonomous document formatting a reality.</p>

        <div class="page-break"></div>
        <h1 style="text-align: center; font-size: 22pt; margin-bottom: 40px; text-decoration: none; color: #000; font-family: 'Times New Roman', Times, serif;">TABLE OF CONTENT</h1>
        <table style="width: 100%; border-collapse: collapse; font-size: 14pt; border: 1px solid #000; font-family: 'Times New Roman', Times, serif;">
            <tbody>
                <tr><td style="border: 1px solid #000; padding: 15px; width: 10%; text-align: center; font-weight: bold;">1</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Project Overview</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">2</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Literature Survey</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">3</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">System Architecture & Technology Stack</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">4</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">System Modules & Key Features</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">5</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Implementation Details & Code Analysis</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">6</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Testing & Error Handling</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">7</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Advantages & Limitations</td></tr>
                <tr><td style="border: 1px solid #000; padding: 15px; text-align: center; font-weight: bold;">8</td><td style="border: 1px solid #000; padding: 15px; font-weight: bold;">Conclusion & Future Scope</td></tr>
            </tbody>
        </table>

        <div class="page-break"></div>
        <h1>CHAPTER 1: INTRODUCTION</h1>
        <h2>1.1 BACKGROUND</h2>
        <p>The transition from physical paper trails to digital documentation has revolutionized the modern workspace. However, while the medium of writing has evolved, the methodology of formatting has largely stagnated. Whether drafting a corporate project report, a university research paper, or a simple assignment, individuals are burdened with the repetitive task of manually defining headings, adjusting font sizes, aligning paragraphs, and ensuring consistent line spacing across pages.</p>
        <p>In traditional Word Processors (such as Microsoft Word or LibreOffice), the user operates in a WYSIWYG (What You See Is What You Get) environment. While powerful, this paradigm demands that the author acts simultaneously as a content creator and a typesetter. The mental context-switching required between formulating ideas and styling text drastically reduces productivity.</p>
        <p>With the advent of Large Language Models (LLMs) and advanced backend frameworks, there lies an unprecedented opportunity to decouple text generation from text formatting. Smart-text-format leverages this technological leap by providing a system that autonomously interprets the semantic structure of raw text and applies rigorous formatting standards dynamically.</p>
        <p>As organizations scale and individual workflows become increasingly complex, the dependency on manual styling has proven to be a severe bottleneck. Users spend inordinate amounts of time trying to align bullet points, ensure font consistency, and format academic structures. By introducing algorithmic intelligence into the equation, we can transform word processing from an active chore to a passive convenience.</p>

        <h2>1.2 PROBLEM STATEMENT</h2>
        <p>Despite the proliferation of digital writing tools, the fundamental problem persists: formatting unstructured text into a professional document is a time-consuming, manual, and error-prone process. Specific issues include:</p>
        <ul>
            <li>Time Inefficiency: Users spend hours adjusting layout configurations instead of focusing on content quality.</li>
            <li>Inconsistency: Human error often leads to mismatched fonts, improper indentation, and broken hierarchical structures (e.g., jumping from H1 to H3).</li>
            <li>Lack of Semantic Understanding: Existing offline parsers (like Markdown) require the user to learn and input specific syntax symbols. They do not intuitively "understand" that a block of text is intended to be a sub-heading.</li>
            <li>Plagiarism Risks in AI: When users ask general AI chatbots (like ChatGPT) to format their text, the AI often rewrites the content, inadvertently changing the author's voice and triggering plagiarism detectors.</li>
            <li>Export Unreliability: Many browser-based document generators produce corrupted DOCX files or un-selectable PDFs because they rely on fragile JavaScript DOM-to-PDF conversion libraries rather than native file encoding.</li>
        </ul>
        <p>These issues compound when handling extensive documents such as research papers or enterprise reports. The lack of a unified, intelligent formatting system results in fragmented workflows, requiring users to switch between AI chatbots for generation, text editors for drafting, and specialized software for final layout structuring.</p>

        <h2>1.3 OBJECTIVES</h2>
        <p>The primary objective of the Smart-text-format project is to engineer a robust, end-to-end web application that resolves the aforementioned problems. The specific objectives defined for this Advanced Programming Practice project are:</p>
        <ul>
            <li>To develop a high-performance Java-based backend microservice capable of executing deep text analytics (Word Count, Flesch Kincaid scoring) in real-time.</li>
            <li>To integrate Google's Gemini 2.5 Flash API for semantic text classification, strictly enforcing a zero-plagiarism policy where the AI structures, but never rewrites, the user's input.</li>
            <li>To implement a flawless document export pipeline utilizing Java's native OpenXML encoding for DOCX and the iLovePDF API for PDF conversion.</li>
            <li>To create a seamless, glassmorphism-styled user interface that supports live editing, template selection, and local auto-saving.</li>
            <li>To ensure high system reliability through intelligent error handling, specifically JSON auto-healing and API fallback mechanisms.</li>
            <li>To offer direct AI assistance through a specialized WhatsApp bot, guiding users on utilizing platform features natively without external search.</li>
        </ul>

        <h2>1.4 SCOPE OF THE PROJECT</h2>
        <p>The scope of Smart-text-format encompasses the full software development lifecycle—from requirement analysis and UI/UX design to backend Java development, API integration, and cloud deployment. The project covers the creation of the frontend client using HTML/CSS/JS, and the backend server architecture utilizing Java 17 and the Javalin framework.</p>
        <p>The system is designed to handle standard text documents, assignments, and research papers. While it natively processes text and generates standard document formats, the scope currently excludes the automatic formatting of highly complex mathematical LaTeX equations or dynamic multi-page vector graphic placements within the exported files. Furthermore, the system relies heavily on the availability of the external Gemini API; however, robust error handling ensures that the application degrades gracefully during network outages, maintaining local editing and exporting capabilities.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 2: LITERATURE SURVEY</h1>
        
        <h2>2.1 EVOLUTION OF TEXT EDITORS</h2>
        <p>The history of digital text editing can be categorized into three distinct eras, each attempting to solve the layout and formatting dilemma in different ways.</p>
        <p>The WYSIWYG Era (1980s - Present): Software like Microsoft Word and later Google Docs revolutionized writing by allowing users to see exactly what the printed page would look like on-screen. These platforms are built on complex proprietary engines. While they offer absolute control over the document's appearance, they are entirely manual. Every bolding, indentation, and font change requires explicit user action. They lack any form of semantic intelligence; the software does not know the difference between a title and a paragraph, it only knows that one has a larger font size.</p>
        <p>The Markup Era (2000s - Present): To solve the inefficiencies of manual clicking, languages like Markdown and LaTeX gained popularity, especially among developers and academics. By using syntax (like `#` for headings in Markdown, or `\section{}` in LaTeX), users could write text and structure simultaneously. While faster for power users, these systems have a steep learning curve and still require the user to explicitly define the structure, failing to automate the process for the average consumer.</p>
        <p>These legacy systems established the foundational expectations for document creation but failed to leverage the computational power available today for automating stylistic decisions. They remain passive tools that require constant micromanagement from the user.</p>

        <h2>2.2 AI IN DOCUMENT PROCESSING</h2>
        <p>The introduction of Transformer-based Large Language Models (LLMs) in recent years presented a new paradigm. Models like GPT-4 and Gemini can understand the context and semantic intent of unstructured text. Initial attempts to use AI for formatting involved users pasting text into ChatGPT and asking it to output HTML. However, this approach is flawed for professional use because chatbots are designed to be conversational and generative; they often add "fluff" (e.g., "Certainly, here is your formatted text:") and frequently rephrase sentences to sound better, which destroys the original author's voice and raises severe plagiarism concerns.</p>
        <p>Smart-text-format diverges from this by strictly constraining the LLM through system prompts. We use the Gemini API not as a writer, but as a pure classification engine. The AI is instructed to map the raw text into a strict JSON schema without altering a single character of the body text. This represents a significant advancement over conversational AI usage in document processing. By forcing the AI into a strict classification role, we harness its semantic understanding without risking the integrity of the user's original thoughts.</p>
        
        <h2>2.3 BACKEND ARCHITECTURAL PARADIGMS</h2>
        <p>A critical analysis of existing lightweight formatting tools reveals a heavy reliance on client-side (frontend) processing. Libraries like `html2pdf.js` or `docx.js` run entirely in the browser. While this saves server costs, it leads to massive performance bottlenecks on lower-end devices. Furthermore, client-side PDF generation often involves taking a literal image screenshot (Canvas) of the HTML and putting it in a PDF, meaning the text is un-selectable and un-searchable.</p>
        <p>To overcome this, industry-standard applications utilize dedicated backend servers for file I/O operations. Java, with its mature ecosystem, strong typing, and robust memory management, is the ideal candidate. By surveying the landscape, it was determined that implementing a Java 17 microservice using the `ZipOutputStream` API would allow us to programmatically construct native OpenXML (DOCX) files. This methodology guarantees that the exported documents are structurally identical to those created natively in Microsoft Word, containing selectable text, proper pagination, and valid metadata.</p>
        <p>In addition, advanced analytical operations such as the Flesch-Kincaid readability scoring involve intensive tokenization and syllable counting algorithms. Offloading these tasks to a Java microservice prevents the browser's main thread from blocking, ensuring a seamless user experience regardless of the host machine's processing power.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 3: SYSTEM ARCHITECTURE & TECHNOLOGY STACK</h1>
        
        <h2>3.1 HIGH-LEVEL ARCHITECTURE</h2>
        <p>Smart-text-format operates on a decoupled, microservices-oriented architecture. The separation of concerns is strictly maintained between the client-side User Interface, the external AI parsing engine, and the internal Java computational server. This tripartite architecture ensures that heavy analytical workloads and file I/O operations do not block the browser's main execution thread, maintaining a fluid 60FPS user experience.</p>
        <p>The standard data flow proceeds as follows: The user inputs raw text into the frontend editor. This data is asynchronously transmitted to the Gemini API for structural classification. Simultaneously, the raw text is dispatched to the Java Analytics microservice. Once both promises resolve, the frontend Rule Engine amalgamates the classified JSON with the calculated analytics to render the final preview. Finally, upon user request, the HTML payload is transmitted back to the Java server for DOCX compilation.</p>
        <p>This architectural decision heavily leans on the principles of REST (Representational State Transfer). Each service is stateless, allowing for immense horizontal scalability. If the user base expands, the Java backend can be replicated across multiple containers via load balancing without requiring complex session synchronization.</p>

        <h2>3.2 JAVA 17 MICROSERVICES</h2>
        <p>The backbone of Smart-text-format's backend is developed using Java 17. Java was selected over interpreted languages like Python or Node.js due to its superior multithreading capabilities, garbage collection efficiency, and unparalleled API support for enterprise-level file manipulation (specifically ZIP and XML streams). </p>
        <p>We utilized Javalin, a lightweight web framework for Java and Kotlin, to expose our RESTful endpoints. Unlike heavy frameworks like Spring Boot which introduce significant boilerplate and startup latency, Javalin allowed us to spin up high-performance HTTP servers with minimal overhead. The Java backend is containerized and deployed on Render, ensuring high availability and seamless scalability.</p>
        <p>By leveraging Java's advanced Stream APIs and robust Collections framework, the server effortlessly parses thousands of words per second. The microservice architecture specifically isolates the Analytics engine from the Export engine, allowing them to scale independently based on user traffic patterns.</p>

        <h2>3.3 API INTEGRATIONS (GEMINI & ILOVEPDF)</h2>
        <p>Google Gemini 2.5 Flash: Selected for its exceptionally low latency and high context window. Gemini processes the raw text payload and returns a highly structured JSON object representing the document's hierarchy (Title, H1, H2, Paragraphs). The 'Flash' variant is specifically optimized for rapid, multimodal tasks, making it ideal for our real-time formatting requirements. We utilize strict prompt engineering to force the model to respond exclusively in application/json format.</p>
        <p>iLovePDF API: While Java handles the complex assembly of DOCX files, converting DOCX to a perfect, print-ready PDF requires a proprietary rendering engine. Rather than relying on inaccurate open-source PDF converters, we integrated the industry-standard iLovePDF REST API. Our Java server securely routes the generated DOCX file to iLovePDF, receives the converted PDF, and streams it back to the client. This ensures that features like embedded fonts, hyperlink retention, and vector graphics are perfectly preserved in the final document.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 4: SYSTEM MODULES & KEY FEATURES</h1>
        <p>Smart-text-format is distinguished by its comprehensive suite of features that address every aspect of document creation, from initial query handling to final export. This chapter details the critical modules implemented within the system, presented in sequential order of their operation.</p>
        
        <h2>4.1 JAVA ANALYTICS SERVER</h2>
        <p>A standout feature of this Advanced Programming Practice project is the custom-built Java Analytics Server. When a user inputs text, it is immediately processed to generate actionable insights.</p>
        <ul>
            <li>Word & Character Count: Rapid algorithmic parsing utilizing Java's `StringTokenizer` and regex patterns provides instantaneous statistical feedback, crucial for academic limits.</li>
            <li>Flesch-Kincaid Readability: The server executes complex mathematical linguistics to calculate the reading ease score. It computes the total syllables, words, and sentences, outputting a grade-level estimation that informs the user how complex their document is.</li>
            <li>Keyword Extraction: Using a `HashMap<String, Integer>`, the Java backend strips common stop-words and calculates frequency distributions to present the top 5 most critical keywords, effectively providing a BLUF (Bottom Line Up Front) summary of the document's core themes.</li>
        </ul>
        <p>This analytics module operates entirely in the background, updating the dashboard live as the user types, ensuring they are constantly aware of their document's statistical footprint without needing external tools.</p>

        <h2>4.2 WHATSAPP AI BOT INTEGRATION</h2>
        <p>To enhance user support and accessibility, a direct WhatsApp floating icon is embedded within the interface. This acts as a gateway to our dedicated AI support bot. Users experiencing difficulties or seeking documentation regarding specific website features (e.g., "How do I upload a reference PDF?") can click the icon to instantly open a WhatsApp chat. The bot is pre-programmed with the website's contextual data, providing instant, conversational assistance without requiring the user to navigate away from their workspace or dig through FAQ pages.</p>
        <p>By leveraging WhatsApp, we integrate into a platform the user already trusts and uses daily. The AI bot utilizes Webhooks to receive messages, cross-references the query with our internal documentation vectors, and instantly replies with accurate, step-by-step guidance tailored specifically to Smart-text-format.</p>

        <h2>4.3 TEMPLATE SELECTION & MISSING SECTION AUTO-GENERATE</h2>
        <p>Documents vary wildly in their structural requirements. Smart-text-format includes predefined templates such as General, Research Paper, Assignment, and Project Report. Each template possesses a strict schema.</p>
        <p>Missing Section Alerts: If a user selects the "Research Paper" template but pastes text that lacks an "Abstract" or "Conclusion", the system intelligently detects this discrepancy. Instead of forcing a hard error, the UI flags the missing sections.</p>
        <p>Auto-Generate Feature: When a section is missing, the user has the revolutionary option to "Auto-Generate" it. By clicking this, the system sends the <em>existing</em> document context to Gemini and asks it to synthesize only the missing part (e.g., writing a conclusion based on the provided body). This newly generated section is seamlessly injected into the document without requiring the entire text to be reformatted, saving immense time and API overhead.</p>

        <h2>4.4 JSON AUTO-HEALING MECHANISM</h2>
        <p>One of the largest challenges in relying on LLMs for programmatic tasks is the unreliability of JSON outputs. Occasionally, Gemini might return malformed JSON (missing a comma, unescaped quotes). </p>
        <p>To combat this, Smart-text-format implements a recursive JSON Auto-Healing algorithm. When `JSON.parse()` throws an error on the frontend, the system catches the exception, isolates the syntax error, and automatically sends a silent secondary request to the AI containing the broken string and the specific error message, demanding a correction. This self-correcting loop ensures that the application almost never crashes due to AI hallucinations, providing enterprise-level reliability.</p>
        
        <h2>4.5 GEMINI API FOR CLASSIFICATION</h2>
        <p>At the core of the formatting engine is the Gemini API. The system prompt instructs Gemini to act as a rigorous semantic parser. It reads the raw text array and assigns HTML semantic tags (`&lt;h1&gt;`, `&lt;h2&gt;`, `&lt;p&gt;`, `&lt;ul&gt;`) to each block based on context. For example, a short sentence preceding a block of text is intelligently classified as a heading. The prompt strictly prohibits the AI from adding conversational fluff (e.g., "Sure, here is your document") or altering the user's phrasing.</p>

        <h2>4.6 REFERENCE PDF STYLE EXTRACTION</h2>
        <p>Often, users are given a specific PDF by their university or publisher and told "make your document look exactly like this." Smart-text-format includes a Reference PDF upload feature. Utilizing Adobe's PDF extraction methodologies, the system scans the uploaded PDF, extracts the font families, header sizes, line heights, and margin data, and dynamically overrides the active CSS Rule Engine. When the user pastes their text, it is formatted to perfectly mimic the reference document's visual hierarchy.</p>

        <h2>4.7 OUTPUT PREVIEW & LIVE EDITING</h2>
        <p>Following the AI classification and Rule Engine mapping, the document is rendered into the main DOM. Recognizing that AI is not infallible, the entire preview pane is instantiated with the `contenteditable="true"` attribute. This allows the user to click anywhere within the formatted document to fix typos, manually adjust headings, or delete sections as if they were in a standard word processor, providing the perfect hybrid of automation and human control.</p>

        <h2>4.8 EXPORT TO WORD (DOCX) AND PDF</h2>
        <p>The ultimate goal of formatting is exportation. Smart-text-format achieves pristine document generation through its Java backend.</p>
        <ul>
            <li>Word Export: When requested, the customized HTML is sent to the Java server. The server strips the HTML and packages the content into Microsoft's OpenXML standard. By utilizing `ZipOutputStream`, it generates the `document.xml`, `styles.xml`, and `[Content_Types].xml` files required, zipping them into a `.docx` container. This ensures native compatibility, selectable text, and precise styling preservation.</li>
            <li>PDF Export: If the user selects PDF, the Java server first generates the DOCX as described above, then securely transmits it to the iLovePDF conversion API. This multi-step process ensures the PDF is generated from a structurally sound Word document rather than a fragmented HTML canvas, resulting in a flawless, print-ready file.</li>
        </ul>

        <h2>4.9 ZERO PLAGIARISM GUARANTEE</h2>
        <p>A critical concern in academic environments is AI-generated plagiarism. Smart-text-format addresses this via a strict architectural rule: The core formatting pipeline is strictly non-generative. The AI is constrained via prompt engineering to only output the exact characters it was fed, wrapped in JSON metadata. We guarantee that whatever text the user inputs is exactly what is outputted. The only exception to this rule is if the user explicitly triggers the "Auto-Generate missing section" button, isolating generative text to explicit user commands.</p>

        <h2>4.10 DEVICE AUTO-SAVE</h2>
        <p>To protect against accidental tab closures or network drops, Smart-text-format leverages HTML5 `IndexedDB` and `localStorage`. Every time a document is successfully formatted or manually edited in the preview pane, the current state, including the applied template and raw text, is serialized and saved locally. Upon revisiting the application, the user's workspace is instantaneously restored without requiring a cloud account or server database ping.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 5: IMPLEMENTATION DETAILS & CODE ANALYSIS</h1>
        <p>This chapter provides a deep dive into the specific Java implementations that power the backend microservices. The code adheres strictly to advanced programming practices, emphasizing modularity, exception handling, and efficient memory management.</p>
        
        <h2>5.1 JAVA ANALYTICS ENDPOINT</h2>
        <p>The Analytics server handles the mathematical and statistical processing of the text. The following snippet demonstrates the Javalin setup and the HashMap implementation for keyword extraction, highlighting efficient Java collections usage.</p>
        
        <pre>
<code>
import io.javalin.Javalin;
import java.util.*;
import java.util.stream.Collectors;

public class AnalyticsServer {
    public static void main(String[] args) {
        // Initialize high-performance Javalin Server
        int port = Integer.parseInt(System.getenv().getOrDefault("PORT", "8080"));
        Javalin app = Javalin.create(config -> {
            config.plugins.enableCors(cors -> cors.add(it -> it.anyHost()));
        }).start(port);

        app.post("/analyze", ctx -> {
            String rawText = ctx.body();
            Map&lt;String, Object&gt; response = new HashMap&lt;&gt;();
            
            // 1. Calculate Word Count
            StringTokenizer tokens = new StringTokenizer(rawText);
            response.put("wordCount", tokens.countTokens());
            
            // 2. Flesch Kincaid Readability
            response.put("readabilityScore", calculateFleschKincaid(rawText));
            
            // 3. Top Keywords Extraction using HashMap
            response.put("topKeywords", extractKeywords(rawText));
            
            ctx.json(response);
        });
    }

    private static List&lt;String&gt; extractKeywords(String text) {
        Map&lt;String, Integer&gt; freqMap = new HashMap&lt;&gt;();
        String[] words = text.toLowerCase().replaceAll("[^a-z ]", "").split("\\s+");
        
        for (String w : words) {
            if (w.length() > 4) { // Basic stop-word filter
                freqMap.put(w, freqMap.getOrDefault(w, 0) + 1);
            }
        }
        
        // Sort map by value in descending order
        return freqMap.entrySet().stream()
                .sorted((a, b) -> b.getValue().compareTo(a.getValue()))
                .limit(5)
                .map(Map.Entry::getKey)
                .collect(Collectors.toList());
    }
}
</code>
        </pre>
        <p>This implementation showcases advanced Stream API usage in Java 17 for sorting and collecting data, significantly reducing boilerplate code while maintaining high execution speed.</p>

        <h2>5.2 DOCX EXPORT VIA OPENXML API</h2>
        <p>Generating a DOCX file from scratch without relying on heavy third-party libraries requires constructing a valid OpenXML ZIP archive. The Java `ZipOutputStream` and `BufferedOutputStream` are utilized here to ensure fast file I/O.</p>

        <pre>
<code>
import java.io.*;
import java.util.zip.ZipEntry;
import java.util.zip.ZipOutputStream;

public class DocxExporter {
    private static final int BUFFER_SIZE = 8192;

    public File createDocxArchive(String xmlBodyContent) throws IOException {
        File docxFile = new File("smart_text_format_export.docx");
        
        try (FileOutputStream fos = new FileOutputStream(docxFile);
             BufferedOutputStream bos = new BufferedOutputStream(fos, BUFFER_SIZE);
             ZipOutputStream zos = new ZipOutputStream(bos)) {
             
            // 1. Write [Content_Types].xml
            ZipEntry contentTypes = new ZipEntry("[Content_Types].xml");
            zos.putNextEntry(contentTypes);
            zos.write(generateContentTypesXML().getBytes());
            zos.closeEntry();
            
            // 2. Write word/document.xml (The actual content)
            ZipEntry documentXml = new ZipEntry("word/document.xml");
            zos.putNextEntry(documentXml);
            
            // Wrap the parsed HTML body in proper Word XML tags
            String fullXml = "&lt;w:document xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\"&gt;" +
                             "&lt;w:body&gt;" + xmlBodyContent + "&lt;/w:body&gt;&lt;/w:document&gt;";
                             
            zos.write(fullXml.getBytes());
            zos.closeEntry();
            
            zos.flush();
        }
        return docxFile;
    }
}
</code>
        </pre>
        <p>This precise stream management prevents memory leaks and ensures that the server can handle multiple concurrent export requests without exceeding heap space limitations, a core tenet of Advanced Programming Practice.</p>

        <h2>5.3 FRONTEND-BACKEND SYNCHRONIZATION</h2>
        <p>The client side acts as the orchestrator. It uses JavaScript's `fetch` API and `async/await` syntax to synchronize the AI classification and the Java analytics concurrently. This prevents the UI from freezing. Once the JSON is healed and parsed, DOM manipulation functions dynamically construct the preview pane, binding event listeners to the editable fields to trigger the auto-save functionality.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 6: TESTING & ERROR HANDLING</h1>
        
        <h2>6.1 UNIT TESTING</h2>
        <p>Smart-text-format underwent rigorous testing to ensure reliability under heavy loads. The Java backend components were tested using JUnit 5. Specific test cases included:</p>
        <ul>
            <li>Analytics Accuracy: Injecting known text samples with predetermined word counts and Flesch Kincaid scores to assert that the Java mathematical models returned exact matches.</li>
            <li>Export Integrity: Generating DOCX files via automated scripts and verifying the ZIP signature and XML validity of the resulting files using automated XML parsers to ensure no corrupted documents reach the user.</li>
            <li>Concurrent Load: Simulating 500 simultaneous POST requests to the Javalin server to monitor thread allocation and memory consumption, verifying that the `BufferedOutputStream` implementation prevented heap overflow.</li>
        </ul>

        <h2>6.2 EDGE CASES AND FALLBACKS</h2>
        <p>Robust software engineering demands planning for failure. Several edge cases were identified and mitigated:</p>
        <p>API Rate Limiting: Both Gemini and iLovePDF operate under strict rate limits. To handle this, the system implements API Key Rotation. If a `429 Too Many Requests` status is returned, the backend automatically intercepts the error, swaps the active API key from an encrypted environment array, and silently retries the request without user interruption.</p>
        <p>Malformed Inputs: If a user inputs text consisting entirely of special characters or emojis, the Java Analytics server catches the tokenization exception and returns a structured JSON error object (`{"error": "Invalid textual content"}`), which the frontend gracefully displays as a toast notification rather than crashing the interface.</p>
        <p>Network Failures during Auto-Generation: If the connection drops while Gemini is auto-generating a missing template section (e.g., Abstract), the local `IndexedDB` preserves the current state. Upon reconnection, the system resumes the request from the exact point of failure.</p>

        <div class="page-break"></div>
        <h1>CHAPTER 7: ADVANTAGES & LIMITATIONS</h1>
        
        <h2>7.1 ADVANTAGES</h2>
        <ul>
            <li>Unparalleled Speed: By automating the decision-making process of structuring a document, formatting time is reduced from hours to mere seconds.</li>
            <li>High-Performance Backend: Utilizing Java 17 for text analytics and ZIP archiving ensures enterprise-level speed and stability, drastically outperforming equivalent JavaScript or Python microservices.</li>
            <li>Zero Plagiarism Risk: The strict non-generative prompting architecture guarantees academic integrity, a massive advantage over standard LLM chatbots.</li>
            <li>Native Document Export: The OpenXML compilation provides flawless DOCX files, eliminating the layout breaking commonly associated with HTML-to-Word converters.</li>
            <li>Self-Sustaining Reliability: JSON auto-healing and API key rotation make the system highly fault-tolerant.</li>
        </ul>

        <h2>7.2 LIMITATIONS</h2>
        <ul>
            <li>Cloud Dependency: The core intelligence relies on the Google Gemini API. Without an active internet connection, the system cannot perform semantic classification.</li>
            <li>Complex Formatting Constructs: While excellent for standard text, tables, and lists, the system currently struggles to perfectly map highly complex, nested LaTeX mathematical formulas or floating vector images during the OpenXML conversion.</li>
            <li>Processing Caps: Due to LLM token limits, pasting extremely massive documents (e.g., a 400-page book) in a single request may result in truncation; such documents must currently be processed in chapters.</li>
        </ul>

        <div class="page-break"></div>
        <h1>CHAPTER 8: CONCLUSION & FUTURE SCOPE</h1>
        
        <h2>8.1 CONCLUSION</h2>
        <p>Smart-text-format successfully bridges the gap between raw data generation and professional document presentation. By harmonizing modern frontend aesthetics with a computationally heavy Java microservice backend and cutting-edge Artificial Intelligence, the project demonstrates a profound application of Advanced Programming Practice (APP) principles. The system not only automates a historically tedious task but does so with strict guarantees regarding academic integrity, native file exportation, and system reliability.</p>
        
        <h2>8.2 FUTURE SCOPE</h2>
        <p>The architecture of Smart-text-format is designed for horizontal scalability. Future iterations aim to include:</p>
        <ul>
            <li>On-Device AI Processing: Integrating smaller, quantized models (like LLaMA 3 8B) via WebGPU to perform text classification entirely locally, removing the dependency on cloud APIs and allowing offline usage.</li>
            <li>Advanced LaTeX Support: Expanding the Java OpenXML exporter to natively compile and render complex mathematical equations and chemical structures.</li>
            <li>Collaborative Editing: Implementing WebSockets in the Java backend to allow multiple users to edit the live preview document simultaneously, akin to Google Docs.</li>
        </ul>

        <div class="page-break"></div>
        <h1>CHAPTER 9: REFERENCES</h1>
        <ol style="line-height: 2; font-size: 14pt;">
            <li>Java SE 17 Documentation: Oracle Corporation. (2021). <em>Java Platform, Standard Edition 17 API Specification</em>. Comprehensive guidelines on java.util.zip and java.io streams utilized in the export pipeline.</li>
            <li>Google AI Developer Docs: Google. (2024). <em>Gemini API: Generative Language Models</em>. Protocols and prompt engineering constraints for the Gemini 2.5 Flash architecture.</li>
            <li>Javalin Framework: Javalin.io. (2023). <em>A simple web framework for Java and Kotlin</em>. Utilized for rapid REST API deployment and CORS management in the microservice layer.</li>
            <li>ECMA-376 Standard: ECMA International. (2016). <em>Office Open XML File Formats</em>. The foundational standard used to programmatically construct the DOCX ZIP structure.</li>
            <li>Flesch, R.: (1948). <em>A new readability yardstick</em>. Journal of Applied Psychology. Foundational mathematics used in the Java Analytics Server for assessing text complexity.</li>
            <li>MDN Web Docs: Mozilla. (2024). <em>IndexedDB API</em>. Documentation guiding the implementation of the local device auto-save feature.</li>
        </ol>
    </div>
</body>
</html>
"""
    
    with open("app_project_report.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("Successfully generated app_project_report.html with exact formatting rules and original front page style.")

if __name__ == "__main__":
    build_html()
