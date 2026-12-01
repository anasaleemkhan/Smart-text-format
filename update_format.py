import re

with open('generate_app_report.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Front Page Replacement
front_page_old = r'''        <div class=\"front-page\" style=\"text-align: center;\">.*?</div>
        </div>
"""'''
front_page_new = '''        <div class="front-page" style="text-align: center; border: 2px solid #000; padding: 40px; box-sizing: border-box; height: 100%;">
            <div style="width: 100%;">
                <div style="font-family: 'Times New Roman', Times, serif; font-size: 16pt; font-weight: bold; margin-bottom: 20px;">
                    SRM INSTITUTE OF SCIENCE & TECHNOLOGY DELHI NCR<br>CAMPUS, MODINAGAR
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
"""'''
content = re.sub(front_page_old, front_page_new, content, flags=re.DOTALL)

# 2. Bonafide Certificate Loop Replacement
bonafide_old = r'''    team_members = \[.*?    \]\n    \n    for member in team_members:.*?    html_content \+= f\"\"\"
        <div class=\"page-break\"></div>
        <div class=\"certificate\">.*?</div>
        </div>
\"\"\"'''

bonafide_new = '''    html_content += """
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
                    <div class="sig-name" style="font-weight: bold; margin-top: 40px;">Dr. Avneesh Vashisht</div>
                    <div style="font-weight: bold;">HOD (CSE)</div>
                </div>
            </div>
        </div>
"""'''
content = re.sub(bonafide_old, bonafide_new, content, flags=re.DOTALL)

# 3. Acknowledgement Replacement
ack_old = r'''        <div class=\"page-break\"></div>
        <h1>ACKNOWLEDGEMENT</h1>
        <p>The success and final outcome of this project required a lot of guidance and assistance.*?</div>'''

ack_new = '''        <div class="page-break"></div>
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
        </div>'''
content = re.sub(ack_old, ack_new, content, flags=re.DOTALL)

# 4. Table of Content Replacement
toc_old = r'''        <div class=\"page-break\"></div>
        <h1 style=\"text-decoration: underline;\">TABLE OF CONTENT</h1>
        <table>.*?</table>'''

toc_new = '''        <div class="page-break"></div>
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
        </table>'''
content = re.sub(toc_old, toc_new, content, flags=re.DOTALL)

with open('generate_app_report.py', 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated successfully")
